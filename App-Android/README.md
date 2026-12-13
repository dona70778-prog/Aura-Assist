# Aura Assist · App Android

Wrapper Android (Flutter + WebView) del prototipo browser approvato
`../Prototipo/Aura-Assist-catalogo-15.html`, copiato in `assets/catalogo-15.html`.
L'app è autosufficiente: il catalogo funziona offline come nel browser.

## Build

Prerequisiti: Flutter (stable), JDK 17, Android SDK.

```
flutter pub get
flutter build apk --release
```

L'APK si genera in `build/app/outputs/flutter-apk/app-release.apk`.

## Firma

La build release firma con `android/key.properties` + keystore alla radice di
`App-Android`. Entrambi sono esclusi dal repository (`.gitignore`): senza i
file di firma la build usa la chiave debug e resta installabile in collaudo.

Per rigenerare il keystore (sostituire la password con una robusta):

```
keytool -genkeypair -v -keystore aura-assist.keystore -alias aura ^
  -keyalg RSA -keysize 2048 -validity 10000
```

Poi creare `android/key.properties`:

```
storePassword=<password>
keyPassword=<password>
storeFile=../../aura-assist.keystore
keyAlias=aura
```

Nota: `storeFile` è relativo alla cartella `android/app` del modulo, quindi
risale di due livelli fino alla radice di `App-Android`.

## Aggiornare il contenuto

Il catalogo vive in `../Prototipo/Aura-Assist-catalogo-15.html`. Dopo ogni
modifica al prototipo, ricopiare il file in `assets/catalogo-15.html` e
recompilare l'APK. La versione in `pubspec.yaml` va aumentata a ogni rilascio.

## Nota sul contenuto

Aura Assist è una guida visiva per tecnici della climatizzazione: dal sintomo
a un'osservazione o misura, poi alla verifica successiva. Le illustrazioni sono
originali e generiche; per i modelli reali vale il manuale ufficiale della
stessa variante. Vedi il README principale del progetto.