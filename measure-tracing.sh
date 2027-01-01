#!/usr/bin/env bash
# Trial: measure-tracing.py on the newest saved dev assessment of an app, then the same findings verified on
# both copies. Results go to measure/<app>/ and are pushed to the branch of the run.
set -euo pipefail
app=$1 findings=$2 slug=$1-standard
case $app in juice-shop) trace=0.7 verify=3.1 ;; *) trace=0.5 verify=2.0 ;; esac
dir=$(ls -d results/"$app"/standard/*_dev_* | sort | tail -1)
saved=$dir/appsec-assessment-$slug.yaml
out=measure/$app
mkdir -p "$out"
python3.12 -m venv "$RUNNER_TEMP/tracing"
"$RUNNER_TEMP/tracing/bin/pip" install -q .work/analyzer-checkout
commit=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["target"]["commit"])' "$dir/run-$slug.json")
repo=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["target"]["repo"])' "$dir/run-$slug.json")
source=$RUNNER_TEMP/source
git init -q "$source"
git -C "$source" fetch -q --depth 1 "$repo" "$commit"
git -C "$source" checkout -q --detach FETCH_HEAD
"$RUNNER_TEMP/tracing/bin/python" measure-tracing.py "$saved" .work/analyzer-checkout "$source" "$out" --usd "$trace"
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
push() {
  git add measure
  git commit -q -m "$1" && { git pull -q --rebase --autostash origin "$GITHUB_REF_NAME"; git push -q origin "HEAD:$GITHUB_REF_NAME"; }
}
push "measure: request tracing of $app"
cp "$saved" "$RUNNER_TEMP/saved.yaml" && cp suite.toml "$RUNNER_TEMP/suite.toml"
# The cost limit of this trial, for the app and the default.
sed -i -E "s/^cost_limit = .*/cost_limit = $verify/" suite.toml
status=0
for arm in control traced; do
  cp "$out/$arm.yaml" "$saved"
  ./run-suite.py --verify-only --local-verifier --analyzer dev --verifier dev \
    --verifier-checkout .work/verifier-checkout --depth standard --verify-minutes 75 \
    --verify-findings "$findings" "$app" 2>&1 | tee "$out/$arm.log" || status=1
  run=$(ls -d .work/runs/"$app"/standard/* | sort | tail -1)
  mkdir -p "$out/$arm"
  find "$run/verification" -maxdepth 1 -type f \( -name '*.yaml' -o -name '*.txt' -o -name '*.json' -o -name 'console.log' \) \
    ! -name 'scope.yaml' -exec cp {} "$out/$arm/" \;
  sleep 2
done
cp "$RUNNER_TEMP/saved.yaml" "$saved" && cp "$RUNNER_TEMP/suite.toml" suite.toml
push "measure: verification of $app without and with traced requests"
exit $status
