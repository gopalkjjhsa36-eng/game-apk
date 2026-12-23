[app]
title = Tic Tac Toe
package.name = tictactoe
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3==3.11.9,hostpython3==3.11.9,kivy==2.3.1
orientation = portrait
fullscreen = 0

android.permissions = 
android.api = 34
android.minapi = 24
android.ndk = 28c
android.skip_update = False
android.accept_sdk_license = True
android.archs = arm64-v8a

[buildozer]
log_level = 2
warn_on_root = 1
