#!/usr/bin/env bash
# Trial, for the branch of the run only: measure-tracing.py on the newest saved dev assessment of an app, the
# chosen findings verified with the traced requests, and those confirmed then verified without them. Results go to
# measure/<app>/ and are pushed. With DRY_RUN=true no model is called and nothing is pushed.
#   measure-tracing.sh APP T-001,T-002
set -euo pipefail
app=$1 findings=$2 slug=$1-standard
case $app in
  juice-shop) trace=0.5 traced=4.6 control=1.5 ;;
  *) trace=0.5 traced=3.4 control=1.1 ;;
esac
dir=$(ls -d results/"$app"/standard/*_dev_* | sort | tail -1)
saved=$dir/appsec-assessment-$slug.yaml
out=measure/$app
mkdir -p "$out"
field() { python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["target"][sys.argv[2]])' "$dir/run-$slug.json" "$1"; }
source=$RUNNER_TEMP/source
git init -q "$source"
git -C "$source" fetch -q --depth 1 "$(field repo)" "$(field commit)"
git -C "$source" checkout -q --detach FETCH_HEAD
python3.12 -m venv "$RUNNER_TEMP/tracing"
"$RUNNER_TEMP/tracing/bin/pip" install -q .work/analyzer-checkout
fake=() dry=()
if [ "${DRY_RUN:-}" = true ]; then fake=(--fake) dry=(--dry-run); fi
"$RUNNER_TEMP/tracing/bin/python" measure-tracing.py "$saved" .work/analyzer-checkout "$source" "$out" \
  --usd "$trace" "${fake[@]}"
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
push() {
  [ "${DRY_RUN:-}" = true ] && return 0
  git add measure
  git diff --cached --quiet && return 0
  git commit -q -m "$1"
  git pull -q --rebase --autostash origin "$GITHUB_REF_NAME"
  git push -q origin "HEAD:$GITHUB_REF_NAME"
}
push "measure: request tracing of $app"
if [ "${DRY_RUN:-}" != true ] && grep -q '"answered": \[\]' "$out/tracing.json"; then
  echo "::error::the step worked out no runtime test; nothing to verify"
  exit 1
fi
cp "$saved" "$RUNNER_TEMP/saved.yaml"
cp suite.toml "$RUNNER_TEMP/suite.toml"
verify() {  # ARM FINDINGS USD
  cp "$out/$1.yaml" "$saved"
  sed -E "s/^cost_limit = .*/cost_limit = $3/" "$RUNNER_TEMP/suite.toml" > suite.toml
  local status=0 run
  ./run-suite.py --verify-only --local-verifier --analyzer dev --verifier dev \
    --verifier-checkout .work/verifier-checkout --depth standard --verify-minutes 120 \
    --verify-findings "$2" "${dry[@]}" "$app" 2>&1 | tee "$out/$1.log" || status=1
  cp "$RUNNER_TEMP/saved.yaml" "$saved"
  cp "$RUNNER_TEMP/suite.toml" suite.toml
  [ "${DRY_RUN:-}" = true ] && return "$status"
  run=$(ls -d .work/runs/"$app"/standard/*/verification | sort | tail -1)
  mkdir -p "$out/$1"
  cp "$run"/verification.yaml "$run"/verification.md "$run"/console.log "$out/$1/" || status=1
  return "$status"
}
status=0
verify traced "$findings" "$traced" || status=1
push "measure: verification of $app with traced requests"
[ "${DRY_RUN:-}" = true ] && exit "$status"
confirmed=$("$RUNNER_TEMP/tracing/bin/python" - "$out/traced/verification.yaml" <<'PY'
import sys, yaml
rows = yaml.safe_load(open(sys.argv[1]))["results"]
print(",".join(sorted({row["finding_ref"]["id"] for row in rows if row["verdict"] == "confirmed"})))
PY
)
echo "Confirmed with traced requests: ${confirmed:-none}"
if [ -n "$confirmed" ]; then
  verify control "$confirmed" "$control" || status=1
  push "measure: verification of $app without traced requests"
fi
exit "$status"
