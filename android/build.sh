set -e
P=/tmp/apk/proj; B=/tmp/apk/build; AJ=/usr/lib/android-sdk/platforms/android-23/android.jar
rm -rf $B; mkdir -p $B/classes $B/assets/www
cp /mnt/project-files/norsk-app/{index.html,style.css,app.js,content.js,content2.js} $B/assets/www/
mkdir -p $B/assets/www/audio && cp /mnt/project-files/norsk-app/audio/*.json $B/assets/www/audio/
aapt2 compile --dir $P/res -o $B/res.zip
aapt2 link -I $AJ --manifest $P/AndroidManifest.xml -A $B/assets -o $B/base.apk $B/res.zip --min-sdk-version 21 --target-sdk-version 34 --version-code 3 --version-name 0.3
javac -nowarn --release 8 -cp $AJ -d $B/classes $(find $P/src -name '*.java') 2>&1 | grep -v Picked || true
dalvik-exchange --dex --output=$B/classes.dex $B/classes
cd $B && zip -q base.apk classes.dex
zipalign -f -p 4 base.apk aligned.apk
[ -f /tmp/apk/debug.keystore ] || keytool -genkeypair -keystore /tmp/apk/debug.keystore -storepass android -keypass android -alias heinorsk -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=Hei Norsk" 2>&1 | grep -v Picked
apksigner sign --ks /tmp/apk/debug.keystore --ks-pass pass:android --key-pass pass:android --ks-key-alias heinorsk --out HeiNorsk.apk aligned.apk
apksigner verify -v HeiNorsk.apk | head -4
ls -la HeiNorsk.apk
