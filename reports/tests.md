# Дополнительный анализ тестов

## Vulture

Исходная команда: `vulture src tests` после восстановления отступа. Ниже приведены замечания, относящиеся к удалённым присваиваниям в тестах.

```text
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:21: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:43: unused variable 'encodedIncorrect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:76: unused variable 'encodedIncorrect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:101: unused variable 'encodedIncorrect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:133: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:157: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:185: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:318: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:23: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:48: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:68: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:92: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:118: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:144: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:148: unused attribute 'activeSession' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:165: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:190: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:214: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:22: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:44: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:78: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:107: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:129: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:153: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:184: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:223: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:253: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:339: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:371: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:400: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:437: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:471: unused variable 'encoded_password' (60% confidence)
```

Итоговая команда: `vulture src tests vulture_whitelist.py`. Код возврата 3 означает наличие замечаний. Остались 80 установок `return_value` и 5 установок `side_effect`, которые использует `unittest.mock`.

<details>
<summary>Все сообщения итогового запуска</summary>

```text
tests/ru/hse/client/test_regressions.py:13: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/test_regressions.py:14: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:24: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:47: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:91: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:125: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:166: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:169: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:195: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:198: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:234: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:237: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:420: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:423: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:42: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:87: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:139: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:175: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:176: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:218: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:267: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:310: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:24: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:55: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:80: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:83: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:86: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:110: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:141: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:144: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:196: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:199: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:227: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:230: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:258: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:261: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:24: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:27: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:51: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:54: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:57: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:99: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:102: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:138: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:141: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:165: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:168: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:171: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:197: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:200: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:203: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:238: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:241: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:244: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:247: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:250: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:290: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:293: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:328: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:332: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:333: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:336: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:367: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:370: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:403: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:406: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:409: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:436: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:439: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:442: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:445: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:471: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:474: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:477: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:510: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:513: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:516: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:519: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:522: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:561: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:564: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:602: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:606: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:609: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:610: unused attribute 'return_value' (60% confidence)
```

</details>

## Bandit

Команда: `bandit -r tests -f json`. Код возврата 1 означает наличие замечаний. Ошибок разбора файлов в обоих запусках — 0.

| Правило | До | После |
| --- | ---: | ---: |
| B101 | 142 | 156 |
| B105 | 33 | 32 |
| B110 | 2 | 0 |
| B311 | 2 | 0 |
| B404 | 1 | 1 |
| B603 | 1 | 1 |
| B607 | 1 | 1 |

По одному замечанию каждого вида из итогового вывода:

```text
tests/ru/hse/client/TestServerClientSystem.py:67: B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:20: B105 Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerClientSystem.py:5: B404 Consider possible security implications associated with the subprocess module.
tests/ru/hse/client/TestServerClientSystem.py:42: B603 subprocess call - check for execution of untrusted input.
tests/ru/hse/client/TestServerClientSystem.py:42: B607 Starting a process with a partial executable path
```

Назначение этих строк объяснено в [разборе Bandit](../README.md#bandit).
