#!/bin/sh
# Baut die Android-App (APK) aus dem Ordner kurs/ ohne Gradle.
# Benötigt (Debian/Ubuntu): aapt2 apksigner zipalign dalvik-exchange android-sdk-platform-23, JDK.
# Signaturschlüssel: KEYSTORE=/pfad/debug.keystore (Alias heinorsk, Passwort android). Wird nicht eingecheckt.
set -e
K=$(cd "$(dirname "$0")/.." && pwd)
A=$K/android; B=${BUILD:-/tmp/apk-kurs}; AJ=/usr/lib/android-sdk/platforms/android-23/android.jar
KS=${KEYSTORE:-/tmp/apk/debug.keystore}
OUT=${OUT:-$B/Norsk-Kurs.apk}
rm -rf $B; mkdir -p $B/classes $B/assets/www $B/res
cp -r $K/index.html $K/manifest.webmanifest $K/css $K/js $K/content $K/icons $K/audio $B/assets/www/
python3 -I $K/tools/icon.py $B/res >/dev/null
aapt2 compile --dir $B/res -o $B/res.zip
aapt2 link -I $AJ --manifest $A/AndroidManifest.xml -A $B/assets -0 mp3 -0 json -o $B/base.apk $B/res.zip \
  --min-sdk-version 21 --target-sdk-version 34
javac -nowarn --release 8 -cp $AJ -d $B/classes $(find $A/src -name '*.java') 2>&1 | grep -v Picked || true
dalvik-exchange --dex --output=$B/classes.dex $B/classes
cd $B && zip -q base.apk classes.dex
zipalign -f -p 4 base.apk aligned.apk
[ -f "$KS" ] || keytool -genkeypair -keystore "$KS" -storepass android -keypass android -alias heinorsk -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=Hei Norsk" 2>&1 | grep -v Picked
apksigner sign --ks "$KS" --ks-pass pass:android --key-pass pass:android --ks-key-alias heinorsk --out "$OUT" aligned.apk
apksigner verify "$OUT" && ls -la "$OUT"
