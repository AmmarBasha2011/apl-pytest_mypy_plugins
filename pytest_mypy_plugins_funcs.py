"""مولّد تلقائياً — مكتبة pytest_mypy_plugins لـ APL.

مكتبة pytest_mypy_plugins للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_mypy_plugins، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_MYPY_PLUGINS_FUNCS = {
    "بيتيست_ميبي_بلوجينس_عنصر_اوتبوت_تشيكير": "pytest_mypy_plugins.item.OutputChecker",
    "بيتيست_ميبي_بلوجينس_عنصر_اوتبوت_تشيكير_تشيك": "pytest_mypy_plugins.item.OutputChecker.check",
    "بيتيست_ميبي_بلوجينس_عنصر_تراك_آخر_ريبر_ينتري": "pytest_mypy_plugins.item.TraceLastReprEntry",
    "بيتيست_ميبي_بلوجينس_عنصر_تراك_آخر_ريبر_ينتري_توتيرمينال": "pytest_mypy_plugins.item.TraceLastReprEntry.toterminal",
    "بيتيست_ميبي_بلوجينس_عنصر_رونير": "pytest_mypy_plugins.item.Runner",
    "بيتيست_ميبي_بلوجينس_عنصر_رونير_شغّل": "pytest_mypy_plugins.item.Runner.run",
    "بيتيست_ميبي_بلوجينس_عنصر_ريبلاك_فباث_ويث_مودول_اسم": "pytest_mypy_plugins.item.replace_fpath_with_module_name",
    "بيتيست_ميبي_بلوجينس_عنصر_ريتورن_كوديس": "pytest_mypy_plugins.item.ReturnCodes",
    "بيتيست_ميبي_بلوجينس_عنصر_شغّل_ميبي_تيبيتشيكينج": "pytest_mypy_plugins.item.run_mypy_typechecking",
    "بيتيست_ميبي_بلوجينس_عنصر_ماك_فيليس": "pytest_mypy_plugins.item.make_files",
    "بيتيست_ميبي_بلوجينس_عنصر_ميب_إلى_ابسباث": "pytest_mypy_plugins.item.maybe_to_abspath",
    "بيتيست_ميبي_بلوجينس_عنصر_ميبي_يكسيكوتور": "pytest_mypy_plugins.item.MypyExecutor",
    "بيتيست_ميبي_بلوجينس_عنصر_ميبي_يكسيكوتور_يكسيكوت": "pytest_mypy_plugins.item.MypyExecutor.execute",
    "بيتيست_ميبي_بلوجينس_عنصر_يامل_تيست_عنصر": "pytest_mypy_plugins.item.YamlTestItem",
    "بيتيست_ميبي_بلوجينس_عنصر_يامل_تيست_عنصر_احذف_ذاكرة_مؤقتة_فيليس": "pytest_mypy_plugins.item.YamlTestItem.remove_cache_files",
    "بيتيست_ميبي_بلوجينس_عنصر_يامل_تيست_عنصر_بريبار_إعداد_ملف": "pytest_mypy_plugins.item.YamlTestItem.prepare_config_file",
    "بيتيست_ميبي_بلوجينس_عنصر_يامل_تيست_عنصر_رونتيست": "pytest_mypy_plugins.item.YamlTestItem.runtest",
    "بيتيست_ميبي_بلوجينس_عنصر_يامل_تيست_عنصر_ريبر_فيلور": "pytest_mypy_plugins.item.YamlTestItem.repr_failure",
    "بيتيست_ميبي_بلوجينس_عنصر_يامل_تيست_عنصر_ريبورتينفو": "pytest_mypy_plugins.item.YamlTestItem.reportinfo",
    "بيتيست_ميبي_بلوجينس_عنصر_يامل_تيست_عنصر_يكسيكوت_يكستينسيون_هوك": "pytest_mypy_plugins.item.YamlTestItem.execute_extension_hook",
    "بيتيست_ميبي_بلوجينس_كوليكت_بارس_باراميتريزيد": "pytest_mypy_plugins.collect.parse_parametrized",
    "بيتيست_ميبي_بلوجينس_كوليكت_بارس_تيست_فيليس": "pytest_mypy_plugins.collect.parse_test_files",
    "بيتيست_ميبي_بلوجينس_كوليكت_بارس_ينفيرونمينت_فاريابليس": "pytest_mypy_plugins.collect.parse_environment_variables",
    "بيتيست_ميبي_بلوجينس_كوليكت_بيتيست_ادوبتيون": "pytest_mypy_plugins.collect.pytest_addoption",
    "بيتيست_ميبي_بلوجينس_كوليكت_بيتيست_كوليكت_ملف": "pytest_mypy_plugins.collect.pytest_collect_file",
    "بيتيست_ميبي_بلوجينس_كوليكت_ساف_سطر_لودير": "pytest_mypy_plugins.collect.SafeLineLoader",
    "بيتيست_ميبي_بلوجينس_كوليكت_ساف_سطر_لودير_كونستروكت_مابينج": "pytest_mypy_plugins.collect.SafeLineLoader.construct_mapping",
    "بيتيست_ميبي_بلوجينس_كوليكت_فاليدات_ستشيما": "pytest_mypy_plugins.collect.validate_schema",
    "بيتيست_ميبي_بلوجينس_كوليكت_ملف": "pytest_mypy_plugins.collect.File",
    "بيتيست_ميبي_بلوجينس_كوليكت_يامل_تيست_ملف": "pytest_mypy_plugins.collect.YamlTestFile",
    "بيتيست_ميبي_بلوجينس_كوليكت_يامل_تيست_ملف_كوليكت": "pytest_mypy_plugins.collect.YamlTestFile.collect",
    "بيتيست_ميبي_بلوجينس_كونفيجس_اربط_تومل_كونفيجس": "pytest_mypy_plugins.configs.join_toml_configs",
    "بيتيست_ميبي_بلوجينس_كونفيجس_اربط_يني_كونفيجس": "pytest_mypy_plugins.configs.join_ini_configs",
    "بيتيست_ميبي_بلوجينس_وتيلس_احذف_كومون_بريفيكس": "pytest_mypy_plugins.utils.remove_common_prefix",
    "بيتيست_ميبي_بلوجينس_وتيلس_احذف_يمبتي_أسطر": "pytest_mypy_plugins.utils.remove_empty_lines",
    "بيتيست_ميبي_بلوجينس_وتيلس_اسيرت_يكسبيكتيد_ماتشيد_اكتوال": "pytest_mypy_plugins.utils.assert_expected_matched_actual",
    "بيتيست_ميبي_بلوجينس_وتيلس_اوتبوت_ماتشير": "pytest_mypy_plugins.utils.OutputMatcher",
    "بيتيست_ميبي_بلوجينس_وتيلس_اوتبوت_ماتشير_مطابقات": "pytest_mypy_plugins.utils.OutputMatcher.matches",
    "بيتيست_ميبي_بلوجينس_وتيلس_تيبيتشيك_اسيرتيون_خطأ": "pytest_mypy_plugins.utils.TypecheckAssertionError",
    "بيتيست_ميبي_بلوجينس_وتيلس_تيبيتشيك_اسيرتيون_خطأ_أول_سطر": "pytest_mypy_plugins.utils.TypecheckAssertionError.first_line",
    "بيتيست_ميبي_بلوجينس_وتيلس_تيمب_سيس_مودوليس": "pytest_mypy_plugins.utils.temp_sys_modules",
    "بيتيست_ميبي_بلوجينس_وتيلس_تيمب_مسار": "pytest_mypy_plugins.utils.temp_path",
    "بيتيست_ميبي_بلوجينس_وتيلس_تيمب_ينفيرون": "pytest_mypy_plugins.utils.temp_environ",
    "بيتيست_ميبي_بلوجينس_وتيلس_جلب_فونك_أول_لنوم": "pytest_mypy_plugins.utils.get_func_first_lnum",
    "بيتيست_ميبي_بلوجينس_وتيلس_ريندير_تيمبلات": "pytest_mypy_plugins.utils.render_template",
    "بيتيست_ميبي_بلوجينس_وتيلس_فنام_إلى_مودول": "pytest_mypy_plugins.utils.fname_to_module",
    "بيتيست_ميبي_بلوجينس_وتيلس_كد": "pytest_mypy_plugins.utils.cd",
    "بيتيست_ميبي_بلوجينس_وتيلس_مرتب_حسب_ملف_اند_سطر": "pytest_mypy_plugins.utils.sorted_by_file_and_line",
    "بيتيست_ميبي_بلوجينس_وتيلس_يكستراكت_اوتبوت_ماتشيرس_فروم_اوت": "pytest_mypy_plugins.utils.extract_output_matchers_from_out",
    "بيتيست_ميبي_بلوجينس_وتيلس_يكستراكت_اوتبوت_ماتشيرس_فروم_كومينتس": "pytest_mypy_plugins.utils.extract_output_matchers_from_comments",
}

PYTEST_MYPY_PLUGINS_CONSTS = {
    "بيتيست_ميبي_بلوجينس_عنصر_TYPE_تشيكينج": "pytest_mypy_plugins.item.TYPE_CHECKING",
    "بيتيست_ميبي_بلوجينس_عنصر_ريتورن_كوديس_FAIL": "pytest_mypy_plugins.item.ReturnCodes.FAIL",
    "بيتيست_ميبي_بلوجينس_عنصر_ريتورن_كوديس_FATAL_ERROR": "pytest_mypy_plugins.item.ReturnCodes.FATAL_ERROR",
    "بيتيست_ميبي_بلوجينس_عنصر_ريتورن_كوديس_سوكسيس": "pytest_mypy_plugins.item.ReturnCodes.SUCCESS",
    "بيتيست_ميبي_بلوجينس_كوليكت_TYPE_تشيكينج": "pytest_mypy_plugins.collect.TYPE_CHECKING",
    "بيتيست_ميبي_بلوجينس_وتيلس_MIN_LINE_طول_FOR_اليجنمينت": "pytest_mypy_plugins.utils.MIN_LINE_LENGTH_FOR_ALIGNMENT",
}

IMPORT_MODULES = ['pytest_mypy_plugins', 'pytest_mypy_plugins.collect', 'pytest_mypy_plugins.configs', 'pytest_mypy_plugins.item', 'pytest_mypy_plugins.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_mypy_plugins)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_MYPY_PLUGINS_HELP = [
    "# pytest_mypy_plugins - مكتبة pytest_mypy_plugins للغة APL",
]

_PYTEST_MYPY_PLUGINS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_mypy_plugins_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_MYPY_PLUGINS_CONSTS:
        return PYTEST_MYPY_PLUGINS_CONSTS[word]
    if word in PYTEST_MYPY_PLUGINS_FUNCS:
        return PYTEST_MYPY_PLUGINS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_MYPY_PLUGINS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_MYPY_PLUGINS_TOKEN.sub(_pytest_mypy_plugins_replace, text)
