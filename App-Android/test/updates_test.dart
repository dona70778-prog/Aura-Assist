import 'package:aura_assist/updates.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  const name = 'AuraAssist-Android-v1.2.0.apk';
  const url =
      'https://github.com/dona70778-prog/aura-assist/releases/download/v1.2.0/$name';
  Map<String, Object> metadata(
    String link, {
    bool prerelease = false,
    String? digest,
  }) => {
    'draft': false,
    'prerelease': prerelease,
    'tag_name': 'v1.2.0',
    'assets': [
      {
        'name': name,
        'state': 'uploaded',
        'size': 100000000,
        'browser_download_url': link,
        'digest': digest ?? 'sha256:${'a' * 64}',
      },
    ],
  };
  test('official stable APK is chosen', () {
    final r = readUpdate(metadata(url), '1.1.0');
    expect(r?.version, '1.2.0');
    expect(r?.sha, 'a' * 64);
  });
  test('GitHub canonical repository capitalization is accepted', () {
    final mixed = url.replaceFirst('aura-assist', 'Aura-Assist');
    expect(readUpdate(metadata(mixed), '1.1.0')?.url, mixed);
  });
  test('the release path and filename are pinned', () {
    for (final bad in [
      url.replaceFirst('dona70778-prog', 'another-owner'),
      url.replaceFirst('aura-assist', 'other-project'),
      url.replaceFirst('github.com', 'other@github.com'),
      url.replaceFirst('github.com', 'github.com:443'),
      url.replaceFirst('/download/', '/download//'),
      url.replaceFirst('/$name', '/other/$name'),
      url.replaceFirst('AuraAssist', 'auraassist'),
      '$url?x=1',
      '$url#fragment',
    ]) {
      expect(
        () => readUpdate(metadata(bad), '1.1.0'),
        throwsFormatException,
        reason: bad,
      );
    }
  });
  test('same and older releases do not update', () {
    expect(readUpdate(metadata(url), '1.2.0'), isNull);
    expect(readUpdate(metadata(url), '1.12.0'), isNull);
  });
  test('rejects unauthorized URLs, missing hash and pre-release', () {
    expect(
      () => readUpdate(
        metadata(url.replaceFirst('github.com', 'example.org')),
        '1.1.0',
      ),
      throwsFormatException,
    );
    expect(
      () => readUpdate(metadata(url, digest: ''), '1.1.0'),
      throwsFormatException,
    );
    expect(
      () => readUpdate(metadata(url, prerelease: true), '1.1.0'),
      throwsFormatException,
    );
  });
}
