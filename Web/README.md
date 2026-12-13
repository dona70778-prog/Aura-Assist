# Aura Assist web / iPhone

From the repository root, run `python Web/build_iphone.py` (Python with Pillow) whenever the catalogues or maps change. It reuses the assets shipped with Android, adds web navigation, and regenerates `docs/iphone/` and its offline cache version. The web edition does not rebuild or change the Android APK. GitHub Pages serves `main:/docs`. Test with a local HTTP server; use HTTPS in production. On iPhone, open the published page in Safari, then use Share → Add to Home Screen. First launch needs an internet connection to cache the files.

Il catalogo è disponibile in italiano e inglese; le tavole poster restano in italiano. I riferimenti esterni richiedono internet.
