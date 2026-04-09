[app]

title = Suggestion Collector
package.name = suggestioncollector
package.domain = com.irit3

source.dir = ./app
source.include_exts = py,png,jpg,kv,atlas

version = 0.1

requirements = python3,kivy==2.3.0,requests

orientation = portrait
osx.python_version = 3
osx.kivy_version = 2.3.0

fullscreen = 0

android.permissions = INTERNET,RECORD_AUDIO,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE
android.api = 31
android.minapi = 21
android.ndk = 25b
android.sdk = 31
android.accept_sdk_license = True

android.arch = arm64-v8a

android.logcat_filters = *:S python:D

android.add_src = 

android.gradle_dependencies = 

android.add_jars = 

android.add_aars = 

android.manifest.intent_filters = 

android.entrypoint = org.kivy.android.PythonActivity
android.app_theme = "@android:style/Theme.NoTitleBar"

android.presplash_color = #FFFFFF

android.wakelock = False

android.meta_data = 

[buildozer]

log_level = 2

warn_on_root = 1
