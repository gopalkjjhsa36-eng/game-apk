[app]
title = Tic Tac Toe
package.name = tictactoe
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,wav
icon.filename = %(source.dir)s/icon.png
version = 1.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0

android.permissions = 
android.api = 34
android.minapi = 26
android.ndk = 28c
android.skip_update = False
android.accept_sdk_license = True
android.archs = arm64-v8a
p4a.extra_args = --skip-prebuilt

[buildozer]
log_level = 2
warn_on_root = 1
