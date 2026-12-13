import 'dart:convert';
import 'dart:io';

const releaseOwner = 'dona70778-prog';
const releaseRepo = 'aura-assist';

List<int>? parseVersion(String value) {
  final m = RegExp(r'^v?([0-9]{1,6})[.]([0-9]{1,6})[.]([0-9]{1,6})$')
      .firstMatch(value);
  return m == null
      ? null
      : [for (var i = 1; i < 4; i++) int.parse(m.group(i)!)];
}

int compareVersions(List<int> a, List<int> b) {
  for (var i = 0; i < 3; i++) {
    final n = a[i].compareTo(b[i]);
    if (n != 0) return n;
  }
  return 0;
}

class AuraRelease {
  final String version;
  final String url;
  final String sha;
  const AuraRelease(this.version, this.url, this.sha);
}

AuraRelease? readUpdate(Object? data, String installed) {
  if (data is! Map || data['draft'] != false || data['prerelease'] != false) {
    throw const FormatException('release');
  }
  final tag = data['tag_name'];
  final newer = tag is String ? parseVersion(tag) : null;
  final current = parseVersion(installed);
  if (newer == null || current == null) throw const FormatException('version');
  if (compareVersions(newer, current) <= 0) return null;
  final version = newer.join('.');
  final name = 'AuraAssist-Android-v$version.apk';
  final url =
      'https://github.com/$releaseOwner/$releaseRepo/releases/download/v$version/$name';
  final assets = data['assets'];
  if (assets is List) {
    for (final asset in assets) {
      if (asset is! Map ||
          asset['name'] != name ||
          asset['state'] != 'uploaded' ||
          asset['browser_download_url'] != url)
        continue;
      final digest = asset['digest'];
      final size = asset['size'];
      if (digest is String &&
          RegExp(r'^sha256:[0-9a-f]{64}$').hasMatch(digest) &&
          size is int &&
          size > 0 &&
          size <= 180 * 1024 * 1024) {
        return AuraRelease(version, url, digest.substring(7));
      }
    }
  }
  throw const FormatException('asset');
}

Future<AuraRelease?> fetchUpdate(String installed) async {
  final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
  try {
    final request = await client
        .getUrl(
          Uri.https(
            'api.github.com',
            '/repos/$releaseOwner/$releaseRepo/releases/latest',
          ),
        )
        .timeout(const Duration(seconds: 12));
    request.followRedirects = false;
    request.headers.set('Accept', 'application/vnd.github+json');
    request.headers.set('User-Agent', 'AuraAssist-Android');
    final response = await request.close().timeout(const Duration(seconds: 15));
    if (response.statusCode != 200)
      throw const HttpException('GitHub release unavailable');
    final bytes = <int>[];
    await for (final chunk in response.timeout(const Duration(seconds: 12))) {
      if (bytes.length + chunk.length > 1024 * 1024)
        throw const FormatException('size');
      bytes.addAll(chunk);
    }
    return readUpdate(jsonDecode(utf8.decode(bytes)), installed);
  } finally {
    client.close(force: true);
  }
}
