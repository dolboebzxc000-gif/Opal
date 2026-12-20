# Opal Client 0.1 (Fabric MC 1.20.6) — кряк и запуск

Статус (18.12.2026): крякнут и проверен в игре — лицензионный экран пройден любыми
кредами, ClickGUI открывается (Right Shift), мир грузится. Подробности, хеши и
артефакты — в `HANDOFF.md`.

## Как это устроено

- `Opal Client 0.1` — платный Fabric-чит для Minecraft 1.20.6; `Opal-Patcher.jar` —
  Java-агент (`Premain-Class: com.patcherbase.Patcher`), классы `com.patcherbase.*`
  защищены JNIC (нативные методы). Из патчера вырезан `org/objectweb/asm/*`, иначе
  Fabric Loader падает на дубликате ASM-классов.
- Агент вешается на JVM (`-javaagent:`), трансформер находит HTTP-клиент Opal
  (Unirest) и перенаправляет запросы на локальный Undertow-прокси, который отвечает
  на запросы лицензии/init/var заготовленными данными — любой логин проходит.
- `refs/patcher_dec/` — декомпилированные CFR стабы `com.patcherbase.*`
  (видно устройство прокси и трансформера).

## Скрипты

Все скрипты в `scripts/` работают от `%TEMP%\opencode\opal_run` (или `%TEMP%\opencode`)
и не содержат личных путей; Java 21 берётся из `JAVA_HOME` или `java` из PATH.

| Файл | Что делает |
|---|---|
| `setup_opal_run.py` | качает vanilla/Fabric библиотеки и нативы x64, собирает `launch_config.json` |
| `extract_natives.py` | достаёт x64 DLL из `natives-windows` джарников |
| `mk_noasm.py` | собирает `Opal-Patcher-noasm.jar` без ASM и убивает старую JVM по `pid.txt` |
| `launch_opal.py` | запускает игру с `-javaagent` и `launch_config.json`, печатает хвост логов |

## Чего в репозитории нет

Джарники (`bin\Opal.jar`, `Opal-Patcher.jar`, `Opal-Patcher-noasm.jar`),
`launch_config.json`, скриншоты и дампы (локальные артефакты прогона). Исходники
самого чита не публикуются — только скрипты/стабы кряка и описание.
