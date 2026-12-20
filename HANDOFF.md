# Opal Client (Minecraft 1.20.6 Fabric) — кряк и запуск через TLauncher-рантайм

Статус на 2026-12-18: **крякнут и проверен в игре**. Лицензионный экран пройден любыми кредами, открывается ClickGUI (Combat / Movement / AntiCheat / …), мир загружается, FPS 54–56.

## Что это

- Цель: **Opal Client 0.1** — платный Fabric-чит для Minecraft 1.20.6 (`Opal.jar`; в репо не входит, 8 165 146 Б, sha256 `018e7f22cc5fed88125b8aad188424cd659b937c35346b2a341a22c4e07db6ef`).
- Кряк: `Opal-Patcher.jar` (в репо не входит; 7 734 325 Б, sha256 `a8865c6ebf5f1b39bdee7e5205301c24e0b57e8a04a3f6ef120e998898bf4678`) — Java-агент (`Premain-Class: com.patcherbase.Patcher`), классы `com.patcherbase.*` защищены JNIC (native-методы + `dev/jnic/LHGrkd/*`), логика внутри `Opal-Patcher.jar` (Undertow, Unirest).
- Рабочий вариант без дублирующего ASM: `Opal-Patcher-noasm.jar` (в репо не входит; 7 290 355 Б, sha256 `389099584b8d3b8a82d34f3fcf7a5a85b128d8be48777680a5e22b8792849320`) — из патчера вырезан `org/objectweb/asm/*` (147 записей), иначе Fabric Loader 0.20.1 падает: `duplicate ASM classes found on classpath` (у лоадера ASM 9.10.1, в патчере свой).

## Как работает байпас

1. Агент вешается на JVM (`-javaagent:...Opal-Patcher-noasm.jar`).
2. В логе: `Patcher loaded`, `find Unirest`, `find post method` — трансформер (`UnirestTransformer`) находит HTTP-клиент Opal (Unirest) и перенаправляет запросы на локальный Undertow-сервер (`OpalProxyServer`, `startServer`).
3. Прокси отвечает на запросы лицензии/init/var данными из `opal-messages.json` (в логе: `name:Opal`, `ownerid:toyLZH5qbm`, `sessionid:tear`, `type:var`, `varid:yike/ot/aaaaaa/...` — раздача шрифтов/констант).
4. Экран входа Opal (`Welcome to Opal Client! developed by tear, sence, and cedo`) принимает любые креды — проверено `tester` / `tester123`, пускает в главное меню.
5. ClickGUI открывается **Right Shift** (проверено в одиночном мире; меню открылось после загрузки мира).

## Запуск (как проверялось)

- Рантайм-база — установленный **TLauncher** (`%APPDATA%\.minecraft`): vanilla 1.20.6 (assets, libraries, x64 нативы), Java 21 из `JAVA_HOME` или `PATH`.
- Fabric Loader 0.20.1 + fabric-api 0.100.0+1.20.6 докачаны из maven.fabricmc.net, профиль Fabric 1.20.6 собран через `meta.fabricmc.net/v2/versions/loader/1.20.6/0.20.1/profile/json`.
- Нативы: только x64 из `natives-windows` classifier-джарников (не `-x86`/`-arm64`! Первый запуск упал `glfw.dll error 193`, потому что в `natives` попали x86 dll — исправлено скриптом `extract_natives.py`/`fix_natives.py`).
- Подготовленный запуск лежит в `%TEMP%\opencode\opal_run`:
  - `launch_config.json` — classpath, mainClass `net.fabricmc.loader.impl.launch.knot.KnotClient`, natives, patcher
  - `game\mods\Opal.jar`, `game\mods\fabric-api-0.100.0+1.20.6.jar`
  - `natives\` — 9 x64 DLL
- Старт: `python scripts\launch_opal.py 90` из `%TEMP%\opencode` (кавычки/кириллица в cmd-аргументах ломаются — запускать только через `.py`-файл). Аргументы: `--username recovereded --version 1.20.6 --gameDir ... --assetsDir %APPDATA%\.minecraft\assets --assetIndex 16`, Java 21, `-javaagent:...Opal-Patcher-noasm.jar`.
- В репо лежат только `scripts\` и `refs\patcher_dec\`; джарники (`bin\`) и `launch_config.json` в эту копию не входят.
- Для запуска из самого TLauncher (если оператор захочет): положить `Opal.jar` + `fabric-api` в `mods` профиля Fabric 1.20.6 и прописать `-javaagent:C:\...\Opal-Patcher-noasm.jar` в JVM-аргументах версии.

## Проверено (артефакты)

- `%TEMP%\opencode\opal_run\win_cap_0.png` / `step4_loaded.png` — главное меню Opal с ченджлогом.
- `step1..6` скриншоты окна (PrintWindow, т.к. GDI-скриншот OpenGL даёт белый экран):
  - вход принят → меню Opal (Singleplayer/Multiplayer/Alt Manager/…)
  - Singleplayer загрузил мир, открыт ClickGUI: Combat (Anti Bot, Anti Fireball, Auto Clicker, Auto Head, Criticals, Kill Aura, Reach…), Movement (Flight, Glide, Inventory Move, Jesus, Long Jump, No Jump Delay, No Slow, Safe Walk, Speed, Spider, Step, Target Strafe, Velocity…), Anti Cheat (Auto Armor, Auto Potion, Auto Tool, Fast Place, Insult, Inventory Manager, Keep Sprint, No Fall, Sprint…), справа Auto Chest/Scaffold/Timer…
- `latest.log`: `[STDOUT]: find Unirest`, `find post method`, `name:Opal`, `ownerid:toyLZH5qbm`, `type:init`, `type:var`, `sessionid:tear`.
- Игра запускалась под Java 21.

## Заметки / грабли

- В `Opal.jar` классы `wtf/opal/*` обфусцированы (шифрование строк DES/CBC) — для реверса брать `Opal-refmap.json` и миксины, либо дампать классы в рантайме.
- Патчер не трогает HWID по-настоящему: `generateHwid()` в прокси, но любой логин проходит, т.к. ответы эмулируются локально.
- Скриншоты экрана через `PIL.ImageGrab` показывают окно Minecraft белым (OpenGL не захватывается GDI) — использовать `PrintWindow(hwnd, hdc, 2)` + `GetDIBits` (`win_capture.py`).
- Прибить игру: `taskkill /PID <pid> /T /F` или закрыть окно.

## Файлы

- `README.md`, `HANDOFF.md`
- `scripts\launch_opal.py`, `scripts\mk_noasm.py`, `scripts\setup_opal_run.py`, `scripts\extract_natives.py`
- `refs\patcher_dec\` — декомпилированные CFR стабы `com.patcherbase.*` (нативные методы; видно устройство прокси/трансформера)
- В репо не входят: джарники `bin\` (`Opal.jar`, `Opal-Patcher.jar`, `Opal-Patcher-noasm.jar`), `launch_config.json`, скриншоты.
