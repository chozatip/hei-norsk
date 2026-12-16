package de.heinorsk.kurs;

import android.Manifest;
import android.app.Activity;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.webkit.JavascriptInterface;
import android.webkit.PermissionRequest;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.util.HashMap;

// "Norsk" – neue Kursversion (Deutsch → Norwegisch).
// Lädt die Web-App aus den App-Assets über eine feste https-Adresse, damit
// localStorage (Fortschritt), Audio und Mikrofon zuverlässig funktionieren.
public class MainActivity extends Activity {
  private static final String HOST = "appassets.androidplatform.net";
  private static final String BASE = "https://" + HOST + "/";
  private static final int REQ_FILE = 1, REQ_MIC = 2;
  private WebView web;
  private ValueCallback<Uri[]> fileCb;
  private PermissionRequest pendingPerm;

  @Override
  protected void onCreate(Bundle state) {
    super.onCreate(state);
    getWindow().setStatusBarColor(Color.parseColor("#1d6b5b"));
    web = new WebView(this);
    web.setBackgroundColor(Color.parseColor("#f5f7f7"));
    WebSettings s = web.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true);
    s.setMediaPlaybackRequiresUserGesture(false);
    s.setAllowFileAccess(false);
    s.setTextZoom(100);
    web.addJavascriptInterface(new Bridge(), "AndroidBridge");
    web.setWebViewClient(new WebViewClient() {
      @Override
      public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
        if (!HOST.equals(r.getUrl().getHost())) return null;
        String path = r.getUrl().getPath();
        if (path == null || path.equals("/")) path = "/index.html";
        try {
          // Datei vollständig lesen: in.available() ist bei komprimierten Assets unzuverlässig
          // und hat früher Audio nach dem ersten Wort abgeschnitten.
          byte[] data = readAll(getAssets().open("www" + path));
          HashMap<String, String> h = new HashMap<>();
          h.put("Cache-Control", "no-cache");
          h.put("Content-Length", String.valueOf(data.length));
          String m = mime(path);
          boolean text = m.startsWith("text") || m.endsWith("javascript") || m.endsWith("json");
          return new WebResourceResponse(m, text ? "utf-8" : null, 200, "OK", h, new ByteArrayInputStream(data));
        } catch (Exception e) {
          return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", new HashMap<String, String>(), new ByteArrayInputStream(new byte[0]));
        }
      }
    });
    web.setWebChromeClient(new WebChromeClient() {
      @Override
      public void onPermissionRequest(final PermissionRequest req) {
        runOnUiThread(new Runnable() { public void run() {
          if (Build.VERSION.SDK_INT >= 23 && checkSelfPermission(Manifest.permission.RECORD_AUDIO) != PackageManager.PERMISSION_GRANTED) {
            pendingPerm = req;
            requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO}, REQ_MIC);
          } else req.grant(req.getResources());
        }});
      }
      @Override
      public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> cb, FileChooserParams p) {
        if (fileCb != null) fileCb.onReceiveValue(null);
        fileCb = cb;
        Intent i = new Intent(Intent.ACTION_GET_CONTENT);
        i.addCategory(Intent.CATEGORY_OPENABLE);
        i.setType("*/*");
        try { startActivityForResult(Intent.createChooser(i, "Fortschritt importieren"), REQ_FILE); }
        catch (Exception e) { fileCb = null; return false; }
        return true;
      }
    });
    setContentView(web);
    if (state != null) web.restoreState(state); else web.loadUrl(BASE + "index.html");
  }

  @Override
  protected void onActivityResult(int code, int result, Intent data) {
    if (code == REQ_FILE && fileCb != null) {
      Uri u = (result == RESULT_OK && data != null) ? data.getData() : null;
      fileCb.onReceiveValue(u != null ? new Uri[]{u} : null);
      fileCb = null;
    }
  }

  @Override
  public void onRequestPermissionsResult(int code, String[] perms, int[] res) {
    if (code == REQ_MIC && pendingPerm != null) {
      if (res.length > 0 && res[0] == PackageManager.PERMISSION_GRANTED) pendingPerm.grant(pendingPerm.getResources());
      else pendingPerm.deny();
      pendingPerm = null;
    }
  }

  // Export: Fortschritt als Text teilen (z. B. in Drive, Mail oder Notizen speichern).
  class Bridge {
    @JavascriptInterface
    public void saveFile(final String name, final String data) {
      runOnUiThread(new Runnable() { public void run() {
        Intent i = new Intent(Intent.ACTION_SEND);
        i.setType("text/plain");
        i.putExtra(Intent.EXTRA_SUBJECT, name);
        i.putExtra(Intent.EXTRA_TEXT, data);
        startActivity(Intent.createChooser(i, "Fortschritt exportieren"));
      }});
    }
  }

  private static byte[] readAll(InputStream in) throws Exception {
    ByteArrayOutputStream out = new ByteArrayOutputStream();
    byte[] buf = new byte[16384]; int n;
    while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
    in.close();
    return out.toByteArray();
  }

  private static String mime(String p) {
    if (p.endsWith(".html")) return "text/html";
    if (p.endsWith(".js")) return "application/javascript";
    if (p.endsWith(".css")) return "text/css";
    if (p.endsWith(".mp3")) return "audio/mpeg";
    if (p.endsWith(".png")) return "image/png";
    if (p.endsWith(".json") || p.endsWith(".webmanifest")) return "application/json";
    if (p.endsWith(".svg")) return "image/svg+xml";
    return "application/octet-stream";
  }

  @Override
  protected void onSaveInstanceState(Bundle out) { super.onSaveInstanceState(out); web.saveState(out); }

  @Override
  public void onBackPressed() {
    web.evaluateJavascript("window.__back ? String(window.__back()) : 'false'", new ValueCallback<String>() {
      @Override public void onReceiveValue(String v) {
        if (v == null || !v.contains("true")) finish();
      }
    });
  }
}
