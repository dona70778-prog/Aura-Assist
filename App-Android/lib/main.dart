import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:webview_flutter/webview_flutter.dart';

import 'updates.dart';

void main() => runApp(const AuraAssistApp());

class AuraAssistApp extends StatelessWidget {
  const AuraAssistApp({super.key});
  @override
  Widget build(BuildContext context) => MaterialApp(
    title: 'Aura Assist',
    debugShowCheckedModeBanner: false,
    theme: ThemeData(
      colorScheme: ColorScheme.fromSeed(seedColor: const Color(0xFF172A43)),
      useMaterial3: true,
    ),
    home: const CatalogoPage(),
  );
}

class CatalogoPage extends StatefulWidget {
  const CatalogoPage({super.key});
  @override
  State<CatalogoPage> createState() => _CatalogoPageState();
}

class _CatalogoPageState extends State<CatalogoPage> {
  static const _platform = MethodChannel('it.auraassist/platform');
  static const _assets = {
    'assets/catalogo-15.html',
    'assets/catalogo-15-en.html',
  };
  late final WebViewController _controller;
  String _language = 'it';
  String _version = '';
  bool _ready = false;
  bool _failed = false;
  bool _checking = false;
  bool get _en => _language == 'en';
  String t(String it, String en) => _en ? en : it;

  @override
  void initState() {
    super.initState();
    _controller = WebViewController()
      ..setJavaScriptMode(JavaScriptMode.unrestricted)
      ..setNavigationDelegate(
        NavigationDelegate(
          onNavigationRequest: (request) {
            final uri = Uri.tryParse(request.url);
            if (request.isMainFrame &&
                uri != null &&
                uri.scheme == 'file' &&
                _assets.any(
                  (asset) => uri.path == '/android_asset/flutter_assets/$asset',
                )) {
              return NavigationDecision.navigate;
            }
            if (request.isMainFrame &&
                uri != null &&
                uri.scheme == 'https' &&
                uri.host.isNotEmpty) {
              _openExternal(uri);
            }
            return NavigationDecision.prevent;
          },
          onPageFinished: (_) {
            if (mounted && !_failed) setState(() => _ready = true);
          },
          onWebResourceError: (error) {
            if (mounted && error.isForMainFrame == true) {
              setState(() {
                _failed = true;
                _ready = false;
              });
            }
          },
        ),
      );
    _start();
  }

  Future<void> _start() async {
    try {
      final info = await _platform.invokeMapMethod<String, String>('info');
      if (!mounted) return;
      setState(() {
        _language = info?['language'] == 'en' ? 'en' : 'it';
        _version = info?['version'] ?? '';
      });
    } catch (_) {
      /* The offline catalogue still opens. */
    }
    if (mounted) await _load();
  }

  Future<void> _load() async {
    setState(() {
      _ready = false;
      _failed = false;
    });
    try {
      await _controller.loadFlutterAsset(
        _en ? 'assets/catalogo-15-en.html' : 'assets/catalogo-15.html',
      );
    } catch (_) {
      if (mounted) setState(() => _failed = true);
    }
  }

  Future<void> _openExternal(Uri uri) async {
    try {
      await _platform.invokeMethod<void>('openLink', uri.toString());
    } catch (_) {
      if (mounted)
        _toast(
          t('Impossibile aprire il browser.', 'Could not open the browser.'),
        );
    }
  }

  void _toast(String message) {
    final messenger = ScaffoldMessenger.of(context);
    messenger.hideCurrentSnackBar();
    messenger.showSnackBar(SnackBar(content: Text(message)));
  }

  Future<void> _changeLanguage(String value) async {
    if (_checking || _language == value || !_ready && !_failed) return;
    setState(() => _language = value);
    try {
      await _platform.invokeMethod<void>('language', value);
    } catch (_) {}
    if (mounted) await _load();
  }

  Future<void> _update() async {
    if (_checking) return;
    setState(() => _checking = true);
    try {
      final release = await fetchUpdate(_version)
          .timeout(const Duration(seconds: 35));
      if (!mounted) return;
      if (release == null) {
        _toast(
          t('Aura Assist è già aggiornato.', 'Aura Assist is up to date.'),
        );
        return;
      }
      final confirmed = await showDialog<bool>(
        context: context,
        builder: (context) => AlertDialog(
          title: Text(
            t(
              'Disponibile la ${release.version}',
              'Version ${release.version} is available',
            ),
          ),
          content: Text(
            t(
              'Scarica la versione ufficiale da GitHub. Dopo il controllo della firma, Android ti chiederà di confermare l’installazione.',
              'Download the official release from GitHub. Once the signature is verified, Android will ask you to confirm installation.',
            ),
          ),
          actions: [
            TextButton(
              onPressed: () => Navigator.pop(context, false),
              child: Text(t('Annulla', 'Cancel')),
            ),
            FilledButton(
              onPressed: () => Navigator.pop(context, true),
              child: Text(t('Scarica', 'Download')),
            ),
          ],
        ),
      );
      if (!mounted || confirmed != true) return;
      _toast(
        t(
          'Download e verifica dell’aggiornamento…',
          'Downloading and checking the update…',
        ),
      );
      final state = await _platform.invokeMethod<String>('install', {
        'url': release.url,
        'sha': release.sha,
        'version': release.version,
      });
      if (!mounted) return;
      if (state == 'permission') {
        _toast(
          t(
            'Consenti l’installazione per Aura Assist, poi torna e tocca Aggiorna.',
            'Allow installations from Aura Assist, then return and tap Update.',
          ),
        );
      }
    } on PlatformException {
      if (mounted)
        _toast(
          t(
            'Aggiornamento non installato: download, firma o installazione non verificati.',
            'Update not installed: download, signature or installation could not be verified.',
          ),
        );
    } catch (_) {
      if (mounted)
        _toast(
          t(
            'Non riesco a verificare la release su GitHub. Riprova con internet.',
            'Could not verify the GitHub release. Try again when online.',
          ),
        );
    } finally {
      if (mounted) setState(() => _checking = false);
    }
  }

  @override
  Widget build(BuildContext context) => Scaffold(
    backgroundColor: const Color(0xFFF4F7FB),
    appBar: AppBar(
      title: Text(
        _version.isEmpty ? 'Aura Assist' : 'Aura Assist · $_version',
        overflow: TextOverflow.ellipsis,
      ),
      titleTextStyle: const TextStyle(
        fontWeight: FontWeight.w700,
        fontSize: 16,
      ),
      backgroundColor: const Color(0xFF102B4B),
      foregroundColor: Colors.white,
      actions: [
        PopupMenuButton<String>(
          tooltip: t('Lingua', 'Language'),
          enabled: !_checking && (_ready || _failed),
          initialValue: _language,
          onSelected: _changeLanguage,
          itemBuilder: (_) => const [
            PopupMenuItem(value: 'it', child: Text('Italiano')),
            PopupMenuItem(value: 'en', child: Text('English')),
          ],
          child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 14),
            child: Text(_language.toUpperCase()),
          ),
        ),
        TextButton.icon(
          onPressed: _checking || _version.isEmpty ? null : _update,
          style: TextButton.styleFrom(
            foregroundColor: const Color(0xFFFFDC70),
            disabledForegroundColor: Colors.white70,
          ),
          icon: _checking
              ? const SizedBox.square(
                  dimension: 15,
                  child: CircularProgressIndicator(
                    strokeWidth: 2,
                    color: Colors.white,
                  ),
                )
              : const Icon(Icons.system_update_alt, size: 19),
          label: Text(t('Aggiorna', 'Update')),
        ),
        const SizedBox(width: 4),
      ],
    ),
    body: SafeArea(
      top: false,
      child: Stack(
        children: [
          WebViewWidget(controller: _controller),
          if (!_ready)
            Positioned.fill(
              child: ColoredBox(
                color: const Color(0xFFF4F7FB),
                child: Center(
                  child: _failed
                      ? FilledButton(
                          onPressed: _load,
                          child: Text(
                            t(
                              'Riprova ad aprire il catalogo',
                              'Retry opening the catalogue',
                            ),
                          ),
                        )
                      : const CircularProgressIndicator(),
                ),
              ),
            ),
        ],
      ),
    ),
  );
}
