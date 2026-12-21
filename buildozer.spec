[app]
title = Tic Tac Toe
package.name = tictactoe
package.domain = org.game
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,wav
version = 1.0
requirements = python3,kivy==2.3.0
orientation = portrait
fullscreen = 0

# Android SDK & License Settings (Sabse Zaroori)
android.api = 33
android.minapi = 21
android.ndk = 25b
android.accept_sdk_license = True
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1
