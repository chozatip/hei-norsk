package de.heinorsk.app;

import android.app.Activity;
import android.graphics.Color;
import android.os.Build;
import android.os.Bundle;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.webkit.ValueCallback;
import java.io.InputStream;
import java.util.HashMap;
import java.util.Map;

// Lädt die Web-App aus den App-Assets über eine feste https-Adresse,
// damit localStorage (Fortschritt) und Audio zuverlässig funktionieren.
public class MainActivity extends Activity {
  private static final String HOST = "appassets.androidplatform.net";
  private static final String BASE = "https://" + HOST + "/";
  private WebView web;

  @Override
  protected void onCreate(Bundle state) {
    super.onCreate(state);
    if (Build.VERSION.SDK_INT >= 21) getWindow().setStatusBarColor(Color.parseColor("#000000"));
    web = new WebView(this);
    web.setBackgroundColor(Color.parseColor("#ffffff"));
    WebSettings s = web.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true);
    s.setMediaPlaybackRequiresUserGesture(false);
    s.setAllowFileAccess(false);
    web.setWebViewClient(new WebViewClient() {
      @Override
      public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
        if (!HOST.equals(r.getUrl().getHost())) return null;
        String path = r.getUrl().getPath();
        if (path == null || path.equals("/")) path = "/index.html";
        try {
          InputStream in = getAssets().open("www" + path);
          Map<String, String> h = new HashMap<>();
          h.put("Cache-Control", "no-cache");
          h.put("Content-Length", String.valueOf(in.available()));
          return new WebResourceResponse(mime(path), mime(path).startsWith("text") || mime(path).endsWith("javascript") || mime(path).endsWith("json") ? "utf-8" : null, 200, "OK", h, in);
        } catch (Exception e) {
          return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", new HashMap<String, String>(), null);
        }
      }
    });
    setContentView(web);
    if (state != null) web.restoreState(state); else web.loadUrl(BASE + "index.html");
  }

  private static String mime(String p) {
    if (p.endsWith(".html")) return "text/html";
    if (p.endsWith(".js")) return "application/javascript";
    if (p.endsWith(".css")) return "text/css";
    if (p.endsWith(".mp3")) return "audio/mpeg";
    if (p.endsWith(".png")) return "image/png";
    if (p.endsWith(".json")) return "application/json";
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
