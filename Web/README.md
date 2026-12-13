# Aura Assist web / iPhone

From the repository root, run `python Web/build_iphone.py` (Python with Pillow and Beautiful Soup) whenever the catalogues or maps change. It reuses the assets shipped with Android, adds web navigation, and regenerates `docs/iphone/` and its offline cache version. The web edition does not rebuild or change the Android APK. GitHub Pages serves `main:/docs`. Test with a local HTTP server; use HTTPS in production. On iPhone, open the published page in Safari, then use Share → Add to Home Screen. First launch needs an internet connection to cache the files.

Il catalogo è disponibile in italiano e inglese; le 15 tavole sono disponibili anche in inglese. Le edizioni inglesi riusano immagini e richiami delle tavole e i testi delle diagnosi guidate in inglese. I riferimenti esterni richiedono internet.
