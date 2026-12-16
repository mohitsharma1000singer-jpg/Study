set -e
mkdir -p keystore
if [ ! -f keystore/debug.keystore ]; then
  keytool -genkeypair -keystore keystore/debug.keystore -storepass android -keypass android -alias androiddebugkey -keyalg RSA -keysize 2048 -validity 36500 -dname "CN=AIStudy,O=Mohit,C=IN"
  git config user.name "build-bot"
  git config user.email "build-bot@users.noreply.github.com"
  git add keystore/debug.keystore
  git commit -m "Add fixed debug keystore"
  git push || echo "WARNING: could not save keystore"
fi
mkdir -p proj/keystore
cp keystore/debug.keystore proj/keystore/debug.keystore
