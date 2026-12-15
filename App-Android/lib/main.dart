import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:webview_flutter/webview_flutter.dart';

import 'updates.dart';

/// Dati statici delle 15 mappe per ricerca nativa, preferiti, cronologia
const List<MapItem> _mapItems = [
  MapItem(
    number: 1,
    file: '01.html',
    title: 'Si ferma nelle ore più calde',
    subtitle: 'Unità esterna inverter · dal sintomo alla prossima osservazione',
    category: 'Raffreddamento',
    tags: 'si ferma nelle ore piu calde raffreddamento diagnosi 01 arresto sotto carico',
  ),
  MapItem(
    number: 2,
    file: '02.html',
    title: 'Funziona, ma non raffredda',
    subtitle: 'Unità interna inverter · dal sintomo alla prossima osservazione',
    category: 'Raffreddamento',
    tags: 'funziona ma non raffredda raffreddamento diagnosi 02 split interno',
  ),
  MapItem(
    number: 3,
    file: '03.html',
    title: 'Gocciola dallo split',
    subtitle: 'Unità interna · dal sintomo alla prossima osservazione',
    category: 'Condensa',
    tags: 'gocciola dallo split condensa diagnosi 03 acqua sotto lo split',
  ),
  MapItem(
    number: 4,
    file: '04.html',
    title: 'Si accende ma non parte',
    subtitle: 'Unità interna inverter · dal sintomo alla prossima osservazione',
    category: 'Comandi',
    tags: 'si accende ma non parte comandi diagnosi 04 avvio split inverter',
  ),
  MapItem(
    number: 5,
    file: '05.html',
    title: 'In riscaldamento smette di soffiare',
    subtitle: 'Unità esterna inverter · dal sintomo alla prossima osservazione',
    category: 'Riscaldamento',
    tags: 'in riscaldamento smette di soffiare riscaldamento diagnosi 05',
  ),
  MapItem(
    number: 6,
    file: '06.html',
    title: 'Si forma ghiaccio sull\'unità esterna',
    subtitle: 'Unità esterna inverter · dal sintomo alla prossima osservazione',
    category: 'Riscaldamento',
    tags: 'si forma ghiaccio sull unita esterna riscaldamento diagnosi 06',
  ),
  MapItem(
    number: 7,
    file: '07.html',
    title: 'Gocciola dall\'unità esterna',
    subtitle: 'Unità esterna inverter · dal sintomo alla prossima osservazione',
    category: 'Condensa',
    tags: 'gocciola dall unita esterna condensa diagnosi 07',
  ),
  MapItem(
    number: 8,
    file: '08.html',
    title: 'Fa rumore durante il ciclo',
    subtitle: 'Unità esterna/inverter · dal sintomo alla prossima osservazione',
    category: 'Rumore',
    tags: 'fa rumore durante il ciclo rumore diagnosi 08',
  ),
  MapItem(
    number: 9,
    file: '09.html',
    title: 'Esce cattivo odore dallo split',
    subtitle: 'Unità interna · dal sintomo alla prossima osservazione',
    category: 'Qualità dell\'aria',
    tags: 'esce cattivo odore dallo split qualita dell aria diagnosi 09',
  ),
  MapItem(
    number: 10,
    file: '10.html',
    title: 'Il telecomando non comanda lo split',
    subtitle: 'Comando e ricezione · dal sintomo alla prossima osservazione',
    category: 'Comandi',
    tags: 'il telecomando non comanda lo split comandi diagnosi 10',
  ),
  MapItem(
    number: 11,
    file: '11.html',
    title: 'Vicino alla temperatura impostata rallenta',
    subtitle: 'Unità interna · dal sintomo alla prossima osservazione',
    category: 'Raffreddamento',
    tags: 'vicino alla temperatura impostata rallenta raffreddamento diagnosi 11',
  ),
  MapItem(
    number: 12,
    file: '12.html',
    title: 'Non cambia la velocità della ventola interna',
    subtitle: 'Comando e risposta unità · dal sintomo alla prossima osservazione',
    category: 'Comandi',
    tags: 'non cambia la velocita della ventola interna comandi diagnosi 12',
  ),
  MapItem(
    number: 13,
    file: '13.html',
    title: 'Le alette non seguono il comando',
    subtitle: 'Direzione flusso e riscontro · dal sintomo alla prossima osservazione',
    category: 'Comandi',
    tags: 'le alette non seguono il comando comandi diagnosi 13',
  ),
  MapItem(
    number: 14,
    file: '14.html',
    title: 'Nel multisplit un\'unità resta in attesa',
    subtitle: 'Impianto, modi e stato · dal sintomo alla prossima osservazione',
    category: 'Comandi',
    tags: 'nel multisplit un unita resta in attesa comandi diagnosi 14',
  ),
  MapItem(
    number: 15,
    file: '15.html',
    title: 'Riparte senza toccare il telecomando',
    subtitle: 'Timer, rete e indizi · dal sintomo alla prossima osservazione',
    category: 'Comandi',
    tags: 'riparte senza toccare il telecomando comandi diagnosi 15 timer rete indizi',
  ),
];

/// Modello dati per una mappa
class MapItem {
  final int number;
  final String file;
  final String title;
  final String subtitle;
  final String category;
  final String tags;

  const MapItem({
    required this.number,
    required this.file,
    required this.title,
    required this.subtitle,
    required this.category,
    required this.tags,
  });

  String get displayTitle => 'Mappa ${number.toString().padLeft(2, '0')} · $title';
  String get assetPath => 'assets/mappe-stile/$file';

  bool matches(String query) {
    final q = query.toLowerCase().trim();
    if (q.isEmpty) return true;
    return title.toLowerCase().contains(q) ||
        subtitle.toLowerCase().contains(q) ||
        category.toLowerCase().contains(q) ||
        tags.toLowerCase().contains(q) ||
        number.toString() == q;
  }
}

void main() => runApp(const AuraAssistApp());

class AuraAssistApp extends StatefulWidget {
  const AuraAssistApp({super.key});
  @override
  State<AuraAssistApp> createState() => _AuraAssistAppState();
}

class _AuraAssistAppState extends State<AuraAssistApp> {
  ThemeMode _themeMode = ThemeMode.system;

  @override
  void initState() {
    super.initState();
    _loadTheme();
  }

  Future<void> _loadTheme() async {
    final prefs = await SharedPreferences.getInstance();
    final themeIndex = prefs.getInt('theme_mode') ?? 0;
    setState(() => _themeMode = ThemeMode.values[themeIndex]);
  }

  Future<void> _setThemeMode(ThemeMode mode) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setInt('theme_mode', mode.index);
    setState(() => _themeMode = mode);
  }

  @override
  Widget build(BuildContext context) {
    const seedColor = Color(0xFF172A43);
    final lightScheme = ColorScheme.fromSeed(
      seedColor: seedColor,
      brightness: Brightness.light,
    );
    final darkScheme = ColorScheme.fromSeed(
      seedColor: seedColor,
      brightness: Brightness.dark,
    );

    return MaterialApp(
      title: 'Aura Assist',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        colorScheme: lightScheme,
        useMaterial3: true,
        scaffoldBackgroundColor: const Color(0xFFF4F7FB),
        appBarTheme: AppBarTheme(
          backgroundColor: const Color(0xFF102B4B),
          foregroundColor: Colors.white,
          elevation: 0,
          centerTitle: false,
          titleTextStyle: const TextStyle(
            fontWeight: FontWeight.w700,
            fontSize: 16,
            color: Colors.white,
          ),
        ),
        navigationBarTheme: NavigationBarThemeData(
          backgroundColor: const Color(0xFFF4F7FB),
          indicatorColor: seedColor.withValues(alpha: 0.12),
          labelTextStyle: WidgetStateProperty.resolveWith(
            (states) => TextStyle(
              fontSize: 12,
              fontWeight: states.contains(WidgetState.selected)
                  ? FontWeight.w600
                  : FontWeight.w400,
              color: states.contains(WidgetState.selected)
                  ? seedColor
                  : Colors.grey[700],
            ),
          ),
        ),
        cardTheme: CardThemeData(
          elevation: 0,
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(16),
            side: BorderSide(color: Colors.grey[300]!),
          ),
          color: Colors.white,
        ),
      ),
      darkTheme: ThemeData(
        colorScheme: darkScheme,
        useMaterial3: true,
        scaffoldBackgroundColor: const Color(0xFF0B1D30),
        appBarTheme: AppBarTheme(
          backgroundColor: const Color(0xFF081628),
          foregroundColor: Colors.white,
          elevation: 0,
          centerTitle: false,
          titleTextStyle: const TextStyle(
            fontWeight: FontWeight.w700,
            fontSize: 16,
            color: Colors.white,
          ),
        ),
        navigationBarTheme: NavigationBarThemeData(
          backgroundColor: const Color(0xFF0B1D30),
          indicatorColor: Colors.white.withValues(alpha: 0.12),
          labelTextStyle: WidgetStateProperty.resolveWith(
            (states) => TextStyle(
              fontSize: 12,
              fontWeight: states.contains(WidgetState.selected)
                  ? FontWeight.w600
                  : FontWeight.w400,
              color: states.contains(WidgetState.selected)
                  ? Colors.white
                  : Colors.grey[400],
            ),
          ),
        ),
        cardTheme: CardThemeData(
          elevation: 0,
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(16),
            side: BorderSide(color: Colors.grey[800]!),
          ),
          color: const Color(0xFF122840),
        ),
      ),
      themeMode: _themeMode,
      home: HomePage(onThemeChanged: _setThemeMode, currentTheme: _themeMode),
    );
  }
}

class HomePage extends StatefulWidget {
  final ValueChanged<ThemeMode> onThemeChanged;
  final ThemeMode currentTheme;
  const HomePage({
    super.key,
    required this.onThemeChanged,
    required this.currentTheme,
  });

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
  bool _catalogLoading = false;
  bool _mapLoading = false;
  bool get _en => _language == 'en';
  String t(String it, String en) => _en ? en : it;

  // Nuove funzionalità: preferiti, cronologia, ricerca
  final Set<int> _favorites = {};
  final List<int> _recent = [];
  static const int _maxRecent = 5;
  String _mapSearchQuery = '';
  bool _showMapSearch = false;
  final TextEditingController _mapSearchController = TextEditingController();
  late final FocusNode _mapSearchFocus;

  @override
  void initState() {
    super.initState();
    _mapSearchFocus = FocusNode();
    _loadPrefs();
    _catalogController = WebViewController()
      ..setJavaScriptMode(JavaScriptMode.unrestricted)
      ..setBackgroundColor(const Color(0xFFF4F7FB))
      ..setNavigationDelegate(
        NavigationDelegate(
          onNavigationRequest: (request) =>
              _onNavigationRequest(request, _catalogAssets),
          onPageStarted: (_) {
            if (mounted) setState(() => _catalogLoading = true);
          },
          onPageFinished: (_) {
            if (mounted) {
              setState(() {
                _catalogLoading = false;
                _catalogReady = true;
                _catalogFailed = false;
              });
              _injectThemeStyles(_catalogController);
            }
          },
          onWebResourceError: (error) {
            if (mounted && error.isForMainFrame == true) {
              setState(() {
                _catalogLoading = false;
                _catalogFailed = true;
                _catalogReady = false;
              });
            }
          },
        ),
      );
    _mapController = WebViewController()
      ..setJavaScriptMode(JavaScriptMode.unrestricted)
      ..setBackgroundColor(const Color(0xFFF4F7FB))
      ..setNavigationDelegate(
        NavigationDelegate(
          onNavigationRequest: (request) =>
              _onNavigationRequest(request, _mapAssets),
          onPageStarted: (_) {
            if (mounted) setState(() => _mapLoading = true);
          },
          onPageFinished: (_) {
            if (mounted) {
              setState(() {
                _mapLoading = false;
                _mapReady = true;
                _mapFailed = false;
              });
              _injectThemeStyles(_mapController);
            }
          },
          onWebResourceError: (error) {
            if (mounted && error.isForMainFrame == true) {
              setState(() {
                _mapLoading = false;
                _mapFailed = true;
                _mapReady = false;
              });
            }
          },
        ),
      );
    _start();
  }

  @override
  void dispose() {
    _mapSearchController.dispose();
    _mapSearchFocus.dispose();
    super.dispose();
  }

  Future<void> _loadPrefs() async {
    final prefs = await SharedPreferences.getInstance();
    final favs = prefs.getStringList('favorites') ?? [];
    final recents = prefs.getStringList('recent') ?? [];
    setState(() {
      _favorites.addAll(favs.map(int.parse));
      _recent.addAll(recents.map(int.parse));
    });
  }

  Future<void> _savePrefs() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setStringList(
        'favorites', _favorites.map((e) => e.toString()).toList());
    await prefs.setStringList(
        'recent', _recent.map((e) => e.toString()).toList());
  }

  void _toggleFavorite(int mapNumber) {
    setState(() {
      if (_favorites.contains(mapNumber)) {
        _favorites.remove(mapNumber);
      } else {
        _favorites.add(mapNumber);
      }
    });
    _savePrefs();
  }

  void _addToRecent(int mapNumber) {
    setState(() {
      _recent.remove(mapNumber);
      _recent.insert(0, mapNumber);
      if (_recent.length > _maxRecent) _recent.removeLast();
    });
    _savePrefs();
  }

  void _navigateToMap(int mapNumber) {
    if (mapNumber < 1 || mapNumber > 15) return;
    final file = 'assets/mappe-stile/${mapNumber.toString().padLeft(2, '0')}.html';
    _addToRecent(mapNumber);
    if (_currentIndex != 1) {
      setState(() => _currentIndex = 1);
    }
    _mapController.loadFlutterAsset(file);
    _mapSearchController.clear();
    setState(() {
      _mapSearchQuery = '';
      _showMapSearch = false;
    });
    _mapSearchFocus.unfocus();
  }

  List<MapItem> get _filteredMaps {
    if (_mapSearchQuery.isEmpty) return _mapItems;
    return _mapItems.where((m) => m.matches(_mapSearchQuery)).toList();
  }

  List<MapItem> get _favoriteMaps =>
      _mapItems.where((m) => _favorites.contains(m.number)).toList();

  List<MapItem> get _recentMaps =>
      _recent.map((n) => _mapItems.firstWhere((m) => m.number == n)).toList();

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
        _catalogLoading = true;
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
        _mapLoading = true;
      });
      try {
        await _mapController.loadFlutterAsset('assets/mappe-stile/index.html');
      } catch (_) {
        if (mounted) setState(() => _mapFailed = true);
      }
    }
  }

  Future<void> _injectThemeStyles(WebViewController controller) async {
    final isDark = Theme.of(context).brightness == Brightness.dark;
    await controller.runJavaScript('''
      (function() {
        var style = document.getElementById('aura-theme-inject');
        if (!style) {
          style = document.createElement('style');
          style.id = 'aura-theme-inject';
          document.head.appendChild(style);
        }
        style.textContent = `
          :root {
            --ice: ${isDark ? '#0b1d30' : '#eef6fa'};
            --ink: ${isDark ? '#e8eef5' : '#12314a'};
            --muted: ${isDark ? '#8fa3b8' : '#4a657a'};
            --line: ${isDark ? '#1e3a5c' : '#d3e2ec'};
            --navy: ${isDark ? '#e8eef5' : '#0b2135'};
            --yellow-bg: ${isDark ? '#2d2300' : '#fff8dd'};
            --yellow-line: ${isDark ? '#e9bf37' : '#e9bf37'};
            --green-bg: ${isDark ? '#0a2518' : '#eefaf3'};
            --green-line: ${isDark ? '#17945a' : '#b7e3c9'};
          }
          body {
            background: var(--ice) !important;
            color: var(--ink) !important;
          }
          .panel, .view, .card, .tablebox, .idx a, .green, .warn, .note {
            background: ${isDark ? 'var(--navy)' : '#fff'} !important;
            border-color: var(--line) !important;
            color: var(--ink) !important;
          }
          .panel p, .view p, .card p, .cap, .sub, .intro-p, .idx .a, .foot {
            color: var(--muted) !important;
          }
          .stage {
            background: ${isDark ? 'linear-gradient(180deg,#122840,#0b1d30)' : 'linear-gradient(180deg,#ffffff,#f0f8fc)'} !important;
            border-color: var(--line) !important;
          }
          .cut {
            background: ${isDark ? 'linear-gradient(180deg,#122840,#0b1d30)' : 'linear-gradient(180deg,#ffffff,#eef7fb)'} !important;
            border-color: var(--line) !important;
          }
          .card .ph {
            background: ${isDark ? '#0f2c44' : '#eaf4f9'} !important;
          }
          .yellow {
            background: var(--yellow-bg) !important;
            border-color: var(--yellow-line) !important;
          }
          .green {
            background: var(--green-bg) !important;
            border-color: var(--green-line) !important;
          }
          .warn {
            background: var(--yellow-bg) !important;
            border-color: var(--yellow-line) !important;
          }
          .warn p {
            color: ${isDark ? '#f0e6d0' : '#3f4a53'} !important;
            border-color: var(--yellow-line) !important;
          }
          .note {
            background: ${isDark ? '#0f2c44' : '#eaf4f9'} !important;
          }
          .find input {
            background: ${isDark ? '#0f2c44' : '#fff'} !important;
            border-color: var(--line) !important;
            color: var(--ink) !important;
          }
          .pins span {
            background: var(--yellow-bg) !important;
            border-color: var(--yellow-line) !important;
            color: var(--navy) !important;
          }
          .pins i {
            background: var(--navy) !important;
            color: #fff !important;
          }
          table thead th {
            background: ${isDark ? '#081628' : '#0f3352'} !important;
          }
          tbody tr:nth-child(even) {
            background: ${isDark ? '#0f2c44' : '#f4fafd'} !important;
          }
          .card .code {
            background: ${isDark ? 'linear-gradient(180deg,#081628,#0b1d30)' : 'linear-gradient(180deg,#123a58,#0b2135)'} !important;
          }
          .back {
            color: #4fa3d1 !important;
          }
        `;
      })();
    ''');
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
    messenger.showSnackBar(
      SnackBar(
        content: Text(message),
        behavior: SnackBarBehavior.floating,
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
      ),
    );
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
              "Scarica la versione ufficiale da GitHub. Dopo il controllo della firma, Android ti chiederà di confermare l'installazione.",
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

  Future<void> _goBack(WebViewController controller) async {
    if (await controller.canGoBack()) {
      await controller.goBack();
    }
  }

  Future<void> _shareCurrentPage() async {
    try {
      await _platform.invokeMethod<void>('share', {
        'title': 'Aura Assist',
        'text': _currentIndex == 0
            ? t('Guarda Aura Assist - Catalogo diagnostica climatizzatori',
                'Check out Aura Assist - HVAC diagnostic catalog')
            : t('Guarda Aura Assist - Mappe visive diagnostiche',
                'Check out Aura Assist - Visual diagnostic maps'),
        'url': 'https://github.com/dona70778-prog/Aura-Assist',
      });
    } catch (_) {
      _toast(t('Condivisione non disponibile', 'Sharing not available'));
    }
  }

  void _showSettings() {
    showModalBottomSheet(
      context: context,
      isScrollControlled: true,
      backgroundColor: Colors.transparent,
      builder: (context) => _SettingsSheet(
        currentTheme: widget.currentTheme,
        onThemeChanged: widget.onThemeChanged,
        language: _language,
        onLanguageChanged: _changeLanguage,
        version: _version,
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final isCatalog = _currentIndex == 0;
    final ready = isCatalog ? _catalogReady : _mapReady;
    final failed = isCatalog ? _catalogFailed : _mapFailed;
    final loading = isCatalog ? _catalogLoading : _mapLoading;
    final controller = isCatalog ? _catalogController : _mapController;
    final isDark = Theme.of(context).brightness == Brightness.dark;
    final bgColor = isDark ? const Color(0xFF0B1D30) : const Color(0xFFF4F7FB);

    return Scaffold(
      backgroundColor: bgColor,
      appBar: AppBar(
        title: Text(
          _version.isEmpty ? 'Aura Assist' : 'Aura Assist · $_version',
          overflow: TextOverflow.ellipsis,
        ),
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
              child: Text(
                _language.toUpperCase(),
                style: const TextStyle(fontWeight: FontWeight.w600, fontSize: 13),
              ),
            ),
          ),
          if (!isCatalog) ...[
            IconButton(
              tooltip: _showMapSearch ? t('Chiudi ricerca', 'Close search') : t('Cerca mappe', 'Search maps'),
              onPressed: () => setState(() {
                _showMapSearch = !_showMapSearch;
                if (!_showMapSearch) {
                  _mapSearchController.clear();
                  _mapSearchQuery = '';
                  _mapSearchFocus.unfocus();
                } else {
                  _mapSearchFocus.requestFocus();
                }
              }),
              icon: Icon(_showMapSearch ? Icons.close : Icons.search, size: 22),
            ),
            IconButton(
              tooltip: t('Navigazione rapida', 'Quick navigation'),
              onPressed: _showQuickNavDialog,
              icon: const Icon(Icons.keyboard, size: 22),
            ),
          ],
          IconButton(
            tooltip: t('Condividi', 'Share'),
            onPressed: ready ? _shareCurrentPage : null,
            icon: const Icon(Icons.share_outlined, size: 22),
          ),
          TextButton.icon(
            onPressed: _checking || _version.isEmpty ? null : _update,
            style: TextButton.styleFrom(
              foregroundColor: const Color(0xFFFFDC70),
              disabledForegroundColor: isDark ? Colors.white54 : Colors.white70,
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
          IconButton(
            tooltip: t('Impostazioni', 'Settings'),
            onPressed: _showSettings,
            icon: const Icon(Icons.settings_outlined, size: 22),
          ),
        ],
      ),
      body: SafeArea(
        top: false,
        child: Stack(
          children: [
            RefreshIndicator(
              onRefresh: _loadCurrent,
              color: const Color(0xFF172A43),
              backgroundColor: isDark ? const Color(0xFF122840) : Colors.white,
              child: WebViewWidget(controller: controller),
            ),
            if (!ready)
              Positioned.fill(
                child: ColoredBox(
                  color: bgColor,
                  child: Center(
                    child: Column(
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        if (loading)
                          const CircularProgressIndicator()
                        else if (failed)
                          Column(
                            mainAxisSize: MainAxisSize.min,
                            children: [
                              Icon(
                                Icons.error_outline,
                                size: 48,
                                color: Colors.red[400],
                              ),
                              const SizedBox(height: 12),
                              Text(
                                t(
                                  'Impossibile caricare la pagina',
                                  'Failed to load page',
                                ),
                                style: TextStyle(
                                  fontSize: 16,
                                  color: isDark ? Colors.white70 : Colors.grey[700],
                                ),
                              ),
                              const SizedBox(height: 16),
                              FilledButton(
                                onPressed: _loadCurrent,
                                child: Text(t('Riprova', 'Retry')),
                              ),
                            ],
                          )
                        else
                          const CircularProgressIndicator(),
                      ],
                    ),
                  ),
                ),
              ),
            if (ready && isCatalog && _catalogController != controller)
              Positioned.fill(child: Container()), // placeholder

            // Search overlay for Maps tab
            if (!isCatalog && _showMapSearch)
              _MapSearchOverlay(
                controller: _mapSearchController,
                focusNode: _mapSearchFocus,
                query: _mapSearchQuery,
                onQueryChanged: (v) => setState(() => _mapSearchQuery = v),
                onClose: () => setState(() {
                  _showMapSearch = false;
                  _mapSearchController.clear();
                  _mapSearchQuery = '';
                  _mapSearchFocus.unfocus();
                }),
                filteredMaps: _filteredMaps,
                favoriteMaps: _favoriteMaps,
                recentMaps: _recentMaps,
                favorites: _favorites,
                onToggleFavorite: _toggleFavorite,
                onNavigate: _navigateToMap,
                isDark: isDark,
                t: t,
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
            tooltip: t('Catalogo wizard classico', 'Classic wizard catalog'),
          ),
          NavigationDestination(
            icon: const Icon(Icons.map_outlined),
            selectedIcon: const Icon(Icons.map),
            label: t('Mappe', 'Maps'),
            tooltip: t('Mappe visive stile poster', 'Poster-style visual maps'),
          ),
        ],
      ),
    );
  }

  void _showQuickNavDialog() {
    showDialog(
      context: context,
      builder: (context) => _QuickNavDialog(
        mapItems: _mapItems,
        favorites: _favorites,
        onNavigate: _navigateToMap,
        onToggleFavorite: _toggleFavorite,
        isDark: Theme.of(context).brightness == Brightness.dark,
        t: t,
      ),
    );
  }
}

/// Overlay di ricerca nativa per la tab Mappe
class _MapSearchOverlay extends StatelessWidget {
  final TextEditingController controller;
  final FocusNode focusNode;
  final String query;
  final ValueChanged<String> onQueryChanged;
  final VoidCallback onClose;
  final List<MapItem> filteredMaps;
  final List<MapItem> favoriteMaps;
  final List<MapItem> recentMaps;
  final Set<int> favorites;
  final ValueChanged<int> onToggleFavorite;
  final ValueChanged<int> onNavigate;
  final bool isDark;
  final String Function(String, String) t;

  const _MapSearchOverlay({
    required this.controller,
    required this.focusNode,
    required this.query,
    required this.onQueryChanged,
    required this.onClose,
    required this.filteredMaps,
    required this.favoriteMaps,
    required this.recentMaps,
    required this.favorites,
    required this.onToggleFavorite,
    required this.onNavigate,
    required this.isDark,
    required this.t,
  });

  @override
  Widget build(BuildContext context) {
    final bgColor = isDark ? const Color(0xFF0B1D30) : const Color(0xFFF4F7FB);
    final cardColor = isDark ? const Color(0xFF122840) : Colors.white;
    final borderColor = isDark ? Colors.grey[800]! : Colors.grey[300]!;
    final textColor = isDark ? Colors.white : const Color(0xFF0B2135);
    final mutedColor = isDark ? Colors.white60 : Colors.grey[600];
    final accentColor = const Color(0xFF172A43);

    return Positioned.fill(
      child: Material(
        color: bgColor.withValues(alpha: 0.98),
        child: SafeArea(
          child: Column(
            children: [
              // Search bar
              Container(
                padding: const EdgeInsets.fromLTRB(16, 12, 16, 8),
                decoration: BoxDecoration(
                  color: bgColor,
                  border: Border(bottom: BorderSide(color: borderColor)),
                ),
                child: Row(
                  children: [
                    Expanded(
                      child: TextField(
                        controller: controller,
                        focusNode: focusNode,
                        autofocus: true,
                        style: TextStyle(color: textColor, fontSize: 16),
                        decoration: InputDecoration(
                          hintText: t('Cerca sintomo, categoria o numero...', 'Search symptom, category, or number...'),
                          hintStyle: TextStyle(color: mutedColor),
                          prefixIcon: Icon(Icons.search, color: mutedColor),
                          border: OutlineInputBorder(
                            borderRadius: BorderRadius.circular(12),
                            borderSide: BorderSide(color: borderColor),
                          ),
                          enabledBorder: OutlineInputBorder(
                            borderRadius: BorderRadius.circular(12),
                            borderSide: BorderSide(color: borderColor),
                          ),
                          focusedBorder: OutlineInputBorder(
                            borderRadius: BorderRadius.circular(12),
                            borderSide: BorderSide(color: accentColor, width: 2),
                          ),
                          filled: true,
                          fillColor: cardColor,
                          contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
                        ),
                        onChanged: onQueryChanged,
                        onSubmitted: (_) => focusNode.unfocus(),
                      ),
                    ),
                    const SizedBox(width: 8),
                    IconButton(
                      tooltip: t('Chiudi', 'Close'),
                      onPressed: onClose,
                      icon: const Icon(Icons.close, size: 24),
                      style: IconButton.styleFrom(
                        backgroundColor: cardColor,
                        foregroundColor: textColor,
                        minimumSize: const Size(48, 48),
                      ),
                    ),
                  ],
                ),
              ),
              // Results
              Expanded(
                child: ListView(
                  padding: const EdgeInsets.all(16),
                  children: [
                    if (favoriteMaps.isNotEmpty) ...[
                      _SearchSectionHeader(
                        title: t('Preferiti', 'Favorites'),
                        count: favoriteMaps.length,
                        icon: Icons.star,
                        isDark: isDark,
                      ),
                      const SizedBox(height: 8),
                      ...favoriteMaps.map((m) => _MapSearchTile(
                        map: m,
                        isFavorite: true,
                        onTap: () => onNavigate(m.number),
                        onToggleFavorite: () => onToggleFavorite(m.number),
                        isDark: isDark,
                      )),
                      const SizedBox(height: 16),
                    ],
                    if (recentMaps.isNotEmpty) ...[
                      _SearchSectionHeader(
                        title: t('Recenti', 'Recent'),
                        count: recentMaps.length,
                        icon: Icons.history,
                        isDark: isDark,
                      ),
                      const SizedBox(height: 8),
                      ...recentMaps.map((m) => _MapSearchTile(
                        map: m,
                        isFavorite: favorites.contains(m.number),
                        onTap: () => onNavigate(m.number),
                        onToggleFavorite: () => onToggleFavorite(m.number),
                        isDark: isDark,
                      )),
                      const SizedBox(height: 16),
                    ],
                    _SearchSectionHeader(
                      title: query.isEmpty ? t('Tutte le mappe', 'All maps') : t('Risultati', 'Results'),
                      count: filteredMaps.length,
                      icon: query.isEmpty ? Icons.map : Icons.filter_list,
                      isDark: isDark,
                    ),
                    const SizedBox(height: 8),
                    if (filteredMaps.isEmpty)
                      Padding(
                        padding: const EdgeInsets.symmetric(vertical: 32),
                        child: Center(
                          child: Text(
                            t('Nessuna mappa trovata', 'No maps found'),
                            style: TextStyle(color: mutedColor, fontSize: 16),
                          ),
                        ),
                      )
                    else
                      ...filteredMaps.map((m) => _MapSearchTile(
                        map: m,
                        isFavorite: favorites.contains(m.number),
                        onTap: () => onNavigate(m.number),
                        onToggleFavorite: () => onToggleFavorite(m.number),
                        isDark: isDark,
                      )),
                  ],
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

/// Tile per una mappa nella ricerca
class _MapSearchTile extends StatelessWidget {
  final MapItem map;
  final bool isFavorite;
  final VoidCallback onTap;
  final VoidCallback onToggleFavorite;
  final bool isDark;

  const _MapSearchTile({
    required this.map,
    required this.isFavorite,
    required this.onTap,
    required this.onToggleFavorite,
    required this.isDark,
  });

  @override
  Widget build(BuildContext context) {
    final cardColor = isDark ? const Color(0xFF122840) : Colors.white;
    final borderColor = isDark ? Colors.grey[800]! : Colors.grey[300]!;
    final textColor = isDark ? Colors.white : const Color(0xFF0B2135);
    final mutedColor = isDark ? Colors.white60 : Colors.grey[600];
    final accentColor = const Color(0xFF172A43);

    return Card(
      color: cardColor,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(12),
        side: BorderSide(color: borderColor),
      ),
      margin: const EdgeInsets.only(bottom: 8),
      child: InkWell(
        onTap: onTap,
        borderRadius: BorderRadius.circular(12),
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Row(
            children: [
              Container(
                width: 44,
                height: 44,
                decoration: BoxDecoration(
                  color: accentColor.withValues(alpha: 0.12),
                  borderRadius: BorderRadius.circular(10),
                ),
                child: Center(
                  child: Text(
                    map.number.toString().padLeft(2, '0'),
                    style: TextStyle(
                      fontSize: 16,
                      fontWeight: FontWeight.w800,
                      color: accentColor,
                    ),
                  ),
                ),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      map.title,
                      style: TextStyle(
                        fontSize: 15,
                        fontWeight: FontWeight.w700,
                        color: textColor,
                      ),
                      maxLines: 1,
                      overflow: TextOverflow.ellipsis,
                    ),
                    const SizedBox(height: 2),
                    Text(
                      map.subtitle,
                      style: TextStyle(
                        fontSize: 13,
                        color: mutedColor,
                      ),
                      maxLines: 1,
                      overflow: TextOverflow.ellipsis,
                    ),
                    const SizedBox(height: 4),
                    Container(
                      padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
                      decoration: BoxDecoration(
                        color: accentColor.withValues(alpha: 0.12),
                        borderRadius: BorderRadius.circular(6),
                      ),
                      child: Text(
                        map.category,
                        style: TextStyle(
                          fontSize: 11,
                          fontWeight: FontWeight.w600,
                          color: accentColor,
                        ),
                      ),
                    ),
                  ],
                ),
              ),
              IconButton(
                tooltip: isFavorite ? 'Rimuovi dai preferiti' : 'Aggiungi ai preferiti',
                onPressed: onToggleFavorite,
                icon: Icon(
                  isFavorite ? Icons.star : Icons.star_border,
                  color: isFavorite ? Colors.amber : mutedColor,
                  size: 22,
                ),
                constraints: const BoxConstraints(minWidth: 44, minHeight: 44),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

/// Header sezione ricerca
class _SearchSectionHeader extends StatelessWidget {
  final String title;
  final int count;
  final IconData icon;
  final bool isDark;

  const _SearchSectionHeader({
    required this.title,
    required this.count,
    required this.icon,
    required this.isDark,
  });

  @override
  Widget build(BuildContext context) {
    final mutedColor = isDark ? Colors.white60 : Colors.grey[600];
    final accentColor = const Color(0xFF172A43);

    return Row(
      children: [
        Icon(icon, size: 18, color: accentColor),
        const SizedBox(width: 8),
        Text(
          title,
          style: TextStyle(
            fontSize: 14,
            fontWeight: FontWeight.w700,
            color: accentColor,
            letterSpacing: 0.05,
          ),
        ),
        const SizedBox(width: 8),
        Container(
          padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
          decoration: BoxDecoration(
            color: accentColor.withValues(alpha: 0.12),
            borderRadius: BorderRadius.circular(10),
          ),
          child: Text(
            count.toString(),
            style: TextStyle(
              fontSize: 12,
              fontWeight: FontWeight.w600,
              color: accentColor,
            ),
          ),
        ),
      ],
    );
  }
}

/// Dialog navigazione rapida (tastierino 1-15)
class _QuickNavDialog extends StatelessWidget {
  final List<MapItem> mapItems;
  final Set<int> favorites;
  final ValueChanged<int> onNavigate;
  final ValueChanged<int> onToggleFavorite;
  final bool isDark;
  final String Function(String, String) t;

  const _QuickNavDialog({
    required this.mapItems,
    required this.favorites,
    required this.onNavigate,
    required this.onToggleFavorite,
    required this.isDark,
    required this.t,
  });

  @override
  Widget build(BuildContext context) {
    final bgColor = isDark ? const Color(0xFF122840) : Colors.white;
    final borderColor = isDark ? Colors.grey[800]! : Colors.grey[300]!;
    final textColor = isDark ? Colors.white : const Color(0xFF0B2135);
    final mutedColor = isDark ? Colors.white60 : Colors.grey[600];
    final accentColor = const Color(0xFF172A43);

    return Dialog(
      backgroundColor: bgColor,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(20)),
      child: Padding(
        padding: const EdgeInsets.all(20),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Row(
              children: [
                Icon(Icons.keyboard, color: accentColor, size: 24),
                const SizedBox(width: 12),
                Text(
                  t('Navigazione rapida', 'Quick navigation'),
                  style: TextStyle(
                    fontSize: 18,
                    fontWeight: FontWeight.w800,
                    color: textColor,
                  ),
                ),
                const Spacer(),
                IconButton(
                  onPressed: () => Navigator.pop(context),
                  icon: Icon(Icons.close, color: mutedColor),
                  constraints: const BoxConstraints(minWidth: 44, minHeight: 44),
                ),
              ],
            ),
            const SizedBox(height: 8),
            Text(
              t('Tocca un numero per aprire la mappa', 'Tap a number to open the map'),
              style: TextStyle(fontSize: 13, color: mutedColor),
            ),
            const SizedBox(height: 16),
            GridView.builder(
              shrinkWrap: true,
              physics: const NeverScrollableScrollPhysics(),
              gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
                crossAxisCount: 3,
                mainAxisSpacing: 12,
                crossAxisSpacing: 12,
                childAspectRatio: 1.1,
              ),
              itemCount: 15,
              itemBuilder: (context, index) {
                final num = index + 1;
                final map = mapItems.firstWhere((m) => m.number == num);
                final isFav = favorites.contains(num);

                return InkWell(
                  onTap: () {
                    Navigator.pop(context);
                    onNavigate(num);
                  },
                  onLongPress: () => onToggleFavorite(num),
                  borderRadius: BorderRadius.circular(12),
                  child: Container(
                    decoration: BoxDecoration(
                      color: isFav
                          ? Colors.amber.withValues(alpha: 0.15)
                          : accentColor.withValues(alpha: 0.08),
                      borderRadius: BorderRadius.circular(12),
                      border: Border.all(
                        color: isFav ? Colors.amber : borderColor,
                        width: isFav ? 2 : 1,
                      ),
                    ),
                    child: Column(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        Text(
                          num.toString().padLeft(2, '0'),
                          style: TextStyle(
                            fontSize: 22,
                            fontWeight: FontWeight.w800,
                            color: isFav ? Colors.amber[700] : accentColor,
                          ),
                        ),
                        const SizedBox(height: 4),
                        Text(
                          map.title,
                          textAlign: TextAlign.center,
                          style: TextStyle(
                            fontSize: 10,
                            fontWeight: FontWeight.w500,
                            color: textColor,
                          ),
                          maxLines: 2,
                          overflow: TextOverflow.ellipsis,
                        ),
                        if (isFav) ...[
                          const SizedBox(height: 4),
                          Icon(Icons.star, size: 14, color: Colors.amber[700]),
                        ],
                      ],
                    ),
                  ),
                );
              },
            ),
          ],
        ),
      ),
    );
  }
}

class _SettingsSheet extends StatelessWidget {
  final ThemeMode currentTheme;
  final ValueChanged<ThemeMode> onThemeChanged;
  final String language;
  final ValueChanged<String> onLanguageChanged;
  final String version;

  const _SettingsSheet({
    required this.currentTheme,
    required this.onThemeChanged,
    required this.language,
    required this.onLanguageChanged,
    required this.version,
  });

  @override
  Widget build(BuildContext context) {
    final isDark = Theme.of(context).brightness == Brightness.dark;
    final t = (String it, String en) => language == 'en' ? en : it;

    return Container(
      decoration: BoxDecoration(
        color: isDark ? const Color(0xFF122840) : Colors.white,
        borderRadius: const BorderRadius.vertical(top: Radius.circular(24)),
      ),
      padding: const EdgeInsets.fromLTRB(20, 16, 20, 32),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Center(
            child: Container(
              width: 40,
              height: 4,
              margin: const EdgeInsets.only(bottom: 20),
              decoration: BoxDecoration(
                color: isDark ? Colors.white24 : Colors.grey[300],
                borderRadius: BorderRadius.circular(2),
              ),
            ),
          ),
          Text(
            t('Impostazioni', 'Settings'),
            style: TextStyle(
              fontSize: 20,
              fontWeight: FontWeight.w800,
              color: isDark ? Colors.white : const Color(0xFF0B2135),
            ),
          ),
          const SizedBox(height: 24),
          _SectionTitle(t('Aspetto', 'Appearance')),
          const SizedBox(height: 12),
          _ThemeSelector(
            current: currentTheme,
            onChanged: onThemeChanged,
            labels: [
              t('Sistema', 'System'),
              t('Chiaro', 'Light'),
              t('Scuro', 'Dark'),
            ],
          ),
          const SizedBox(height: 24),
          _SectionTitle(t('Lingua', 'Language')),
          const SizedBox(height: 12),
          Row(
            children: [
              Expanded(
                child: _LangButton(
                  label: 'Italiano',
                  selected: language == 'it',
                  onTap: () => onLanguageChanged('it'),
                ),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: _LangButton(
                  label: 'English',
                  selected: language == 'en',
                  onTap: () => onLanguageChanged('en'),
                ),
              ),
            ],
          ),
          const SizedBox(height: 24),
          _SectionTitle(t('Informazioni', 'About')),
          const SizedBox(height: 12),
          _InfoRow(t('Versione', 'Version'), version.isEmpty ? '—' : version),
          const SizedBox(height: 8),
          _InfoRow(
            t('Repository', 'Repository'),
            'github.com/dona70778-prog/Aura-Assist',
          ),
          const SizedBox(height: 8),
          _InfoRow(
            t('Licenza', 'License'),
            t('Proprietario — solo uso interno', 'Proprietary — internal use only'),
          ),
        ],
      ),
    );
  }
}

class _SectionTitle extends StatelessWidget {
  final String text;
  const _SectionTitle(this.text);

  @override
  Widget build(BuildContext context) {
    final isDark = Theme.of(context).brightness == Brightness.dark;
    return Text(
      text.toUpperCase(),
      style: TextStyle(
        fontSize: 13,
        fontWeight: FontWeight.w700,
        letterSpacing: 0.08,
        color: isDark ? Colors.white60 : Colors.grey[600],
      ),
    );
  }
}

class _ThemeSelector extends StatelessWidget {
  final ThemeMode current;
  final ValueChanged<ThemeMode> onChanged;
  final List<String> labels;

  const _ThemeSelector({
    required this.current,
    required this.onChanged,
    required this.labels,
  });

  @override
  Widget build(BuildContext context) {
    final isDark = Theme.of(context).brightness == Brightness.dark;
    final modes = [ThemeMode.system, ThemeMode.light, ThemeMode.dark];
    final icons = [
      Icons.brightness_auto_outlined,
      Icons.light_mode_outlined,
      Icons.dark_mode_outlined,
    ];

    return Row(
      children: List.generate(3, (i) {
        final selected = modes[i] == current;
        return Expanded(
          child: InkWell(
            onTap: () => onChanged(modes[i]),
            borderRadius: BorderRadius.circular(12),
            child: Container(
              padding: const EdgeInsets.symmetric(vertical: 14),
              decoration: BoxDecoration(
                color: selected
                    ? const Color(0xFF172A43).withValues(alpha: isDark ? 0.3 : 0.1)
                    : isDark
                        ? Colors.white.withValues(alpha: 0.05)
                        : Colors.grey[100],
                borderRadius: BorderRadius.circular(12),
                border: Border.all(
                  color: selected
                      ? const Color(0xFF172A43)
                      : isDark
                          ? Colors.white12
                          : Colors.grey[300]!,
                  width: selected ? 2 : 1,
                ),
              ),
              child: Column(
                children: [
                  Icon(
                    icons[i],
                    size: 24,
                    color: selected
                        ? const Color(0xFF172A43)
                        : isDark
                            ? Colors.white70
                            : Colors.grey[700],
                  ),
                  const SizedBox(height: 6),
                  Text(
                    labels[i],
                    style: TextStyle(
                      fontSize: 12,
                      fontWeight: selected ? FontWeight.w600 : FontWeight.w400,
                      color: selected
                          ? const Color(0xFF172A43)
                          : isDark
                              ? Colors.white70
                              : Colors.grey[700],
                    ),
                  ),
                ],
              ),
            ),
          ),
        );
      }),
    );
  }
}

class _LangButton extends StatelessWidget {
  final String label;
  final bool selected;
  final VoidCallback onTap;

  const _LangButton({
    required this.label,
    required this.selected,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    final isDark = Theme.of(context).brightness == Brightness.dark;
    return InkWell(
      onTap: onTap,
      borderRadius: BorderRadius.circular(12),
      child: Container(
        padding: const EdgeInsets.symmetric(vertical: 14),
        decoration: BoxDecoration(
          color: selected
              ? const Color(0xFF172A43).withValues(alpha: isDark ? 0.3 : 0.1)
              : isDark
                  ? Colors.white.withValues(alpha: 0.05)
                  : Colors.grey[100],
          borderRadius: BorderRadius.circular(12),
          border: Border.all(
            color: selected
                ? const Color(0xFF172A43)
                : isDark
                    ? Colors.white12
                    : Colors.grey[300]!,
            width: selected ? 2 : 1,
          ),
        ),
        child: Center(
          child: Text(
            label,
            style: TextStyle(
              fontSize: 14,
              fontWeight: selected ? FontWeight.w600 : FontWeight.w400,
              color: selected
                  ? const Color(0xFF172A43)
                  : isDark
                      ? Colors.white
                      : Colors.grey[700],
            ),
          ),
        ),
      ),
    );
  }
}

class _InfoRow extends StatelessWidget {
  final String label;
  final String value;

  const _InfoRow(this.label, this.value);

  @override
  Widget build(BuildContext context) {
    final isDark = Theme.of(context).brightness == Brightness.dark;
    return Row(
      children: [
        SizedBox(
          width: 100,
          child: Text(
            label,
            style: TextStyle(
              fontSize: 14,
              fontWeight: FontWeight.w500,
              color: isDark ? Colors.white60 : Colors.grey[600],
            ),
          ),
        ),
        Expanded(
          child: Text(
            value,
            style: TextStyle(
              fontSize: 14,
              color: isDark ? Colors.white : const Color(0xFF0B2135),
            ),
            overflow: TextOverflow.ellipsis,
          ),
        ),
      ],
    );
  }
}