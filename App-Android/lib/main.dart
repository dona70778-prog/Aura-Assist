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
    home: const HomePage(),
  );
}

class HomePage extends StatefulWidget {
  const HomePage({super.key});
  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  static const _platform = MethodChannel('it.auraassist/platform');
  static const _catalogAssets = {
    'assets/catalogo-15.html',
    'assets/catalogo-15-en.html',
  };
  static const _mapAssets = {
    'assets/mappe-stile/index.html',
    'assets/mappe-stile/01.html',
    'assets/mappe-stile/02.html',
    'assets/mappe-stile/03.html',
    'assets/mappe-stile/04.html',
    'assets/mappe-stile/05.html',
    'assets/mappe-stile/06.html',
    'assets/mappe-stile/07.html',
    'assets/mappe-stile/08.html',
    'assets/mappe-stile/09.html',
    'assets/mappe-stile/10.html',
    'assets/mappe-stile/11.html',
    'assets/mappe-stile/12.html',
    'assets/mappe-stile/13.html',
    'assets/mappe-stile/14.html',
    'assets/mappe-stile/15.html',
  };

  late final WebViewController _catalogController;
  late final WebViewController _mapController;
  int _currentIndex = 0;
  String _language = 'it';
  String _version = '';
  bool _catalogReady = false;
  bool _catalogFailed = false;
  bool _mapReady = false;
  bool _mapFailed = false;
  bool _checking = false;
  bool get _en => _language == 'en';
  String t(String it, String en) => _en ? en : it;

  @override
  void initState() {
    super.initState();
    _catalogController = WebViewController()
      ..setJavaScriptMode(JavaScriptMode.unrestricted)
      ..setNavigationDelegate(
        NavigationDelegate(
          onNavigationRequest: (request) =>
              _onNavigationRequest(request, _catalogAssets),
          onPageFinished: (_) {
            if (mounted && !_catalogFailed)
              setState(() => _catalogReady = true);
          },
          onWebResourceError: (error) {
            if (mounted && error.isForMainFrame == true) {
              setState(() {
                _catalogFailed = true;
                _catalogReady = false;
              });
            }
          },
        ),
      );
    _mapController = WebViewController()
      ..setJavaScriptMode(JavaScriptMode.unrestricted)
      ..setNavigationDelegate(
        NavigationDelegate(
          onNavigationRequest: (request) =>
              _onNavigationRequest(request, _mapAssets),
          onPageFinished: (_) {
            if (mounted && !_mapFailed) setState(() => _mapReady = true);
          },
          onWebResourceError: (error) {
            if (mounted && error.isForMainFrame == true) {
              setState(() {
                _mapFailed = true;
                _mapReady = false;
              });
            }
          },
        ),
      );
    _start();
  }

  NavigationDecision _onNavigationRequest(
    NavigationRequest request,
    Set<String> allowedAssets,
  ) {
    final uri = Uri.tryParse(request.url);
    if (request.isMainFrame && uri != null && uri.scheme == 'file') {
      final path = uri.path;
      if (allowedAssets.any(
        (asset) => path == '/android_asset/flutter_assets/$asset',
      )) {
        return NavigationDecision.navigate;
      }
    }
    if (request.isMainFrame &&
        uri != null &&
        uri.scheme == 'https' &&
        uri.host.isNotEmpty) {
      _openExternal(uri);
      return NavigationDecision.prevent;
    }
    return NavigationDecision.prevent;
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
    if (mounted) await _loadCurrent();
  }

  Future<void> _loadCurrent() async {
    if (_currentIndex == 0) {
      setState(() {
        _catalogReady = false;
        _catalogFailed = false;
      });
      try {
        await _catalogController.loadFlutterAsset(
          _en ? 'assets/catalogo-15-en.html' : 'assets/catalogo-15.html',
        );
      } catch (_) {
        if (mounted) setState(() => _catalogFailed = true);
      }
    } else {
      setState(() {
        _mapReady = false;
        _mapFailed = false;
      });
      try {
        await _mapController.loadFlutterAsset('assets/mappe-stile/index.html');
      } catch (_) {
        if (mounted) setState(() => _mapFailed = true);
      }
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
    if (_checking || _language == value) return;
    setState(() => _language = value);
    try {
      await _platform.invokeMethod<void>('language', value);
    } catch (_) {}
    if (mounted && _currentIndex == 0) await _loadCurrent();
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
              "Scarica la versione ufficiale da GitHub. Dopo il controllo della firma, Android ti chieder\u00e0 di confermare l'installazione.",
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
          'Download e verifica dell\'aggiornamento...',
          'Downloading and checking the update...',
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
            "Consenti l'installazione per Aura Assist, poi torna e tocca Aggiorna.",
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

  void _onTabChanged(int index) {
    if (index == _currentIndex) return;
    setState(() => _currentIndex = index);
    _loadCurrent();
  }

  @override
  Widget build(BuildContext context) {
    final isCatalog = _currentIndex == 0;
    final ready = isCatalog ? _catalogReady : _mapReady;
    final failed = isCatalog ? _catalogFailed : _mapFailed;
    final controller = isCatalog ? _catalogController : _mapController;

    return Scaffold(
      backgroundColor: const Color(0xFFF4F7FB),
      appBar: AppBar(
        title: Text(
          _version.isEmpty ? 'Aura Assist' : 'Aura Assist \u00b7 $_version',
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
            enabled: !_checking && (ready || failed),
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
            WebViewWidget(controller: controller),
            if (!ready)
              Positioned.fill(
                child: ColoredBox(
                  color: const Color(0xFFF4F7FB),
                  child: Center(
                    child: failed
                        ? FilledButton(
                            onPressed: _loadCurrent,
                            child: Text(
                              t('Riprova ad aprire', 'Retry opening'),
                            ),
                          )
                        : const CircularProgressIndicator(),
                  ),
                ),
              ),
          ],
        ),
      ),
      bottomNavigationBar: NavigationBar(
        selectedIndex: _currentIndex,
        onDestinationSelected: _onTabChanged,
        destinations: [
          NavigationDestination(
            icon: const Icon(Icons.menu_book_outlined),
            selectedIcon: const Icon(Icons.menu_book),
            label: t('Catalogo', 'Catalog'),
          ),
          NavigationDestination(
            icon: const Icon(Icons.map_outlined),
            selectedIcon: const Icon(Icons.map),
            label: t('Mappe', 'Maps (IT)'),
          ),
        ],
      ),
    );
  }
}
