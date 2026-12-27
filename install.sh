#!/bin/sh
# Makes a new project that uses sanguine, and installs Blood first if it is missing.
#
#   curl -fsSL https://raw.githubusercontent.com/SulthanAbiyyu/sanguine/main/install.sh | sh -s my_project
set -eu

blood_version=0.0.23
# tools/example.sh sets these to test a commit before it is on GitHub.
repo=${SANGUINE_REPO:-https://github.com/SulthanAbiyyu/sanguine}
files=${SANGUINE_FILES:-https://raw.githubusercontent.com/SulthanAbiyyu/sanguine/main}
ref=${SANGUINE_REF:---branch=main}

die() { echo "sanguine: $*" >&2; exit 1; }

install_blood() {
  echo "Installing Blood $blood_version into ~/.blood"
  script=$(mktemp)
  curl -fsSL "https://raw.githubusercontent.com/anomalyco/blood/v$blood_version/tools/install/install.sh" -o "$script" || die "could not download the installer of Blood"
  sh "$script" --version "$blood_version" || die "could not install Blood"
  rm -f "$script"
}

# In a function, so that a download that stops halfway runs nothing.
main() {
  name=${1:-my_project}
  case "$name" in
    [!a-z]* | *[!a-z0-9_]*) die "the name may only have a-z, 0-9 and _, and starts with a letter: $name" ;;
  esac
  [ ! -e "$name" ] || die "$name exists already"
  command -v git >/dev/null || die "git is missing"

  before=$PATH
  PATH="$HOME/.blood/bin:$PATH"
  command -v blood >/dev/null || install_blood

  main_file=$(curl -fsSL "$files/examples/iris/main.blood") || die "could not download the example"
  mkdir "$name"
  cd "$name"
  printf '%s\n' "$main_file" | sed "s/^namespace iris$/namespace $name/; /^\/\/\/ .*README/d" > main.blood
  cat > package.blood <<END
Package {
    name: "$name"
    entry: "$name.main"
    caps: [.Env, .Fs, .Scheduler, .Stdio]
}
END
  printf '.blood/\n' > .gitignore
  blood pkg add "$repo" --path=sanguine "$ref" --caps=.Env,.Fs,.Scheduler

  echo
  echo "Made $name. To run it:"
  echo
  PATH=$before
  command -v blood >/dev/null || echo "  export PATH=\"\$HOME/.blood/bin:\$PATH\""
  echo "  cd $name"
  echo "  blood run"
}

main "$@"
