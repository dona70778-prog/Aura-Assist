package it.auraassist.aura_assist

import android.content.Intent
import android.content.pm.PackageInfo
import android.content.pm.PackageManager
import android.net.Uri
import android.os.Build
import android.provider.Settings
import androidx.core.content.FileProvider
import io.flutter.embedding.android.FlutterActivity
import io.flutter.embedding.engine.FlutterEngine
import io.flutter.plugin.common.MethodChannel
import java.io.File
import java.net.HttpURLConnection
import java.net.URL
import java.security.MessageDigest
import java.util.concurrent.atomic.AtomicBoolean

class MainActivity : FlutterActivity() {
    private val downloading = AtomicBoolean(false)

    private fun isOfficialAsset(address: String, version: String): Boolean {
        val parts = address.split('/')
        return parts.size == 9 &&
            parts[0] == "https:" && parts[1].isEmpty() && parts[2] == "github.com" &&
            parts[3].equals("dona70778-prog", ignoreCase = true) &&
            parts[4].equals("aura-assist", ignoreCase = true) &&
            parts[5] == "releases" && parts[6] == "download" &&
            parts[7] == "v$version" && parts[8] == "AuraAssist-Android-v$version.apk"
    }
    private val prefs by lazy { getSharedPreferences("aura_settings", MODE_PRIVATE) }

    override fun configureFlutterEngine(flutterEngine: FlutterEngine) {
        super.configureFlutterEngine(flutterEngine)
        MethodChannel(flutterEngine.dartExecutor.binaryMessenger, "it.auraassist/platform")
            .setMethodCallHandler { call, result ->
                when (call.method) {
                    "info" -> {
                        val installed = packageManager.getPackageInfo(packageName, 0)
                        result.success(mapOf("version" to installed.versionName,
                            "language" to prefs.getString("language", "it")))
                    }
                    "language" -> {
                        val lang = call.arguments as? String
                        if (lang == "it" || lang == "en") {
                            prefs.edit().putString("language", lang).apply()
                            result.success(null)
                        } else result.error("INPUT", null, null)
                    }
                    "openLink" -> {
                        val url = Uri.parse(call.arguments as? String ?: "")
                        if (url.scheme != "https" || url.host.isNullOrBlank() ||
                            !url.userInfo.isNullOrEmpty()) {
                            result.error("INPUT", null, null)
                        } else try {
                            startActivity(Intent(Intent.ACTION_VIEW, url).addCategory(Intent.CATEGORY_BROWSABLE))
                            result.success(null)
                        } catch (_: Exception) { result.error("BROWSER", null, null) }
                    }
                    "install" -> {
                        val link = call.argument<String>("url")
                        val sha = call.argument<String>("sha")
                        val expected = call.argument<String>("version")
                        if (link == null || sha == null || expected == null) {
                            result.error("INPUT", null, null)
                        } else try {
                            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O &&
                                !packageManager.canRequestPackageInstalls()) {
                                startActivity(Intent(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES,
                                    Uri.parse("package:$packageName")))
                                result.success("permission")
                            } else download(link, sha, expected, result)
                        } catch (_: Exception) { result.error("INSTALL", null, null) }
                    }
                    else -> result.notImplemented()
                }
            }
    }

    private fun download(link: String, checksum: String, version: String, result: MethodChannel.Result) {
        val uri = Uri.parse(link)
        if (!checksum.matches(Regex("[a-f0-9]{64}")) || !version.matches(Regex("[0-9]+[.][0-9]+[.][0-9]+")) ||
            uri.scheme != "https" || !uri.host.equals("github.com", true) || uri.port != -1 ||
            !uri.userInfo.isNullOrEmpty() || uri.query != null || uri.fragment != null ||
            !isOfficialAsset(link, version)) {
            result.error("INPUT", null, null)
            return
        }
        if (!downloading.compareAndSet(false, true)) {
            result.error("BUSY", null, null)
            return
        }
        Thread {
            val folder = File(cacheDir, "aura-updates")
            val temp = File(folder, "download.apk")
            val apk = File(folder, "AuraAssist.apk")
            try {
                check(folder.isDirectory || folder.mkdirs())
                var url = URL(link)
                var completed = false
                for (hop in 0..4) {
                    check(url.protocol == "https" && url.userInfo == null && (url.port == -1 || url.port == 443) &&
                        url.host.lowercase() in setOf("github.com", "release-assets.githubusercontent.com", "objects.githubusercontent.com"))
                    val connection = url.openConnection() as HttpURLConnection
                    connection.instanceFollowRedirects = false
                    connection.connectTimeout = 15000
                    connection.readTimeout = 20000
                    connection.setRequestProperty("User-Agent", "AuraAssist-Android")
                    try {
                        val status = connection.responseCode
                        if (status in setOf(301, 302, 303, 307, 308)) {
                            val target = connection.getHeaderField("Location") ?: error("redirect")
                            url = URL(url, target)
                            continue
                        }
                        check(status == 200)
                        val limit = 180L * 1024 * 1024
                        check(connection.contentLengthLong <= limit)
                        val hash = MessageDigest.getInstance("SHA-256")
                        var count = 0L
                        connection.inputStream.use { input ->
                            temp.outputStream().use { output ->
                                val buffer = ByteArray(64 * 1024)
                                while (true) {
                                    val length = input.read(buffer)
                                    if (length < 0) break
                                    count += length
                                    check(count <= limit)
                                    hash.update(buffer, 0, length)
                                    output.write(buffer, 0, length)
                                }
                            }
                        }
                        check(count > 0 && hash.digest().joinToString("") { "%02x".format(it.toInt() and 255) } == checksum)
                        completed = true
                        break
                    } finally { connection.disconnect() }
                }
                check(completed)
                @Suppress("DEPRECATION")
                val flags = if (Build.VERSION.SDK_INT >= 28) PackageManager.GET_SIGNING_CERTIFICATES else PackageManager.GET_SIGNATURES
                val downloaded = packageManager.getPackageArchiveInfo(temp.path, flags) ?: error("APK")
                val current = packageManager.getPackageInfo(packageName, flags)
                val signer = signatures(current)
                check(downloaded.packageName == packageName && downloaded.versionName == version &&
                    buildCode(downloaded) > buildCode(current) && signer.isNotEmpty() && signatures(downloaded) == signer)
                check(!apk.exists() || apk.delete())
                check(temp.renameTo(apk))
                runOnUiThread {
                    try {
                        if (isFinishing || isDestroyed) { result.error("INSTALL", null, null); return@runOnUiThread }
                        val content = FileProvider.getUriForFile(this, "$packageName.updates", apk)
                        val intent = Intent(Intent.ACTION_VIEW)
                            .setDataAndType(content, "application/vnd.android.package-archive")
                            .addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION)
                        startActivity(intent)
                        result.success("installer")
                    } catch (_: Exception) { result.error("INSTALL", null, null) }
                    finally { downloading.set(false) }
                }
            } catch (_: Exception) {
                temp.delete()
                runOnUiThread { downloading.set(false); result.error("DOWNLOAD", null, null) }
            }
        }.start()
    }

    @Suppress("DEPRECATION")
    private fun buildCode(info: PackageInfo): Long =
        if (Build.VERSION.SDK_INT >= 28) info.longVersionCode else info.versionCode.toLong()

    @Suppress("DEPRECATION")
    private fun signatures(info: PackageInfo): Set<String> {
        val certs = if (Build.VERSION.SDK_INT >= 28) info.signingInfo?.apkContentsSigners else info.signatures
        return certs.orEmpty().map { it.toCharsString() }.toSet()
    }
}
