
[app]
android.accept_sdk_license = True

title = EDITH
package.name = edith
package.domain = org.edithassistant

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 0.1.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.minapi = 23
android.archs = arm64-v8a

[buildozer]

log_level = 2
warn_on_root = 1
