"""مولّد تلقائياً — مكتبة xy لـ APL.

مكتبة reflex_xy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية reflex_xy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XY_FUNCS = {
    "ريفليكس_كسي_اسيتس_ريجيستير": "reflex_xy.assets.register",
    "ريفليكس_كسي_بلان_بلان_بيند_خطأ": "reflex_xy.plan.PlanBindError",
    "ريفليكس_كسي_بلان_بلان_خطأ": "reflex_xy.plan.PlanError",
    "ريفليكس_كسي_بلان_بلان_من": "reflex_xy.plan.plan_of",
    "ريفليكس_كسي_بلان_بلان_ميس_خطأ": "reflex_xy.plan.PlanMissError",
    "ريفليكس_كسي_بلان_بويلد_بلان": "reflex_xy.plan.build_plan",
    "ريفليكس_كسي_بلان_تشارت_بلان": "reflex_xy.plan.ChartPlan",
    "ريفليكس_كسي_بلان_تشارت_بلان_بيند": "reflex_xy.plan.ChartPlan.bind",
    "ريفليكس_كسي_بلان_تشارت_بلان_تشارت": "reflex_xy.plan.ChartPlan.chart",
    "ريفليكس_كسي_بلان_ريجيستير_بلان": "reflex_xy.plan.register_plan",
    "ريفليكس_كسي_بلان_ريسيت_بلانس_فور_تيستس": "reflex_xy.plan.reset_plans_for_tests",
    "ريفليكس_كسي_بلان_ريكوير_بلان": "reflex_xy.plan.require_plan",
    "ريفليكس_كسي_بيلود_اسيت_بيلود_اسيت": "reflex_xy.payload_asset.payload_asset",
    "ريفليكس_كسي_توكينس_بارس_بلان_توكين": "reflex_xy.tokens.parse_plan_token",
    "ريفليكس_كسي_توكينس_بارس_توكين": "reflex_xy.tokens.parse_token",
    "ريفليكس_كسي_توكينس_بارسيد_بلان_توكين": "reflex_xy.tokens.ParsedPlanToken",
    "ريفليكس_كسي_توكينس_بارسيد_توكين": "reflex_xy.tokens.ParsedToken",
    "ريفليكس_كسي_توكينس_بويلد_بلان_توكين": "reflex_xy.tokens.build_plan_token",
    "ريفليكس_كسي_توكينس_بويلد_بيانات_توكين": "reflex_xy.tokens.build_data_token",
    "ريفليكس_كسي_توكينس_بويلد_حالة_توكين": "reflex_xy.tokens.build_state_token",
    "ريفليكس_كسي_توكينس_بويلدير_من": "reflex_xy.tokens.builder_of",
    "ريفليكس_كسي_ريجيستري_ريسيت_ريجيستري_فور_تيستس": "reflex_xy.registry.reset_registry_for_tests",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري": "reflex_xy.registry.FigureRegistry",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_ألحق": "reflex_xy.registry.FigureRegistry.append",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_اتاتش_لوب": "reflex_xy.registry.FigureRegistry.attach_loop",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_احذف_يف_كورينت": "reflex_xy.registry.FigureRegistry.remove_if_current",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_امسح_سيليكتيون": "reflex_xy.registry.FigureRegistry.clear_selection",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_بداية_ريبويلد": "reflex_xy.registry.FigureRegistry.begin_rebuild",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_بوبليش": "reflex_xy.registry.FigureRegistry.publish",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_بوبليش_كولومنس": "reflex_xy.registry.FigureRegistry.publish_columns",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_بوبليش_يف_ميسينج": "reflex_xy.registry.FigureRegistry.publish_if_missing",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_بوش_عرض_ميساج": "reflex_xy.registry.FigureRegistry.push_view_message",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_بومب": "reflex_xy.registry.FigureRegistry.bump",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_بيند_بلان": "reflex_xy.registry.FigureRegistry.bind_plan",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_توكينس": "reflex_xy.registry.FigureRegistry.tokens",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_جلب": "reflex_xy.registry.FigureRegistry.get",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_جلب_كولومنس": "reflex_xy.registry.FigureRegistry.get_columns",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_جلب_ويث_ريبويلد_جوارد": "reflex_xy.registry.FigureRegistry.get_with_rebuild_guard",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_ديسكونيكت": "reflex_xy.registry.FigureRegistry.disconnect",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_ريجيستير": "reflex_xy.registry.FigureRegistry.register",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_ريسيت_عرض": "reflex_xy.registry.FigureRegistry.reset_view",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_ريليس": "reflex_xy.registry.FigureRegistry.release",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_ريليس_كولومنس": "reflex_xy.registry.FigureRegistry.release_columns",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_ستشيدول_برودكاست": "reflex_xy.registry.FigureRegistry.schedule_broadcast",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_سوبسكريب": "reflex_xy.registry.FigureRegistry.subscribe",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_سويب": "reflex_xy.registry.FigureRegistry.sweep",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_سويب_فوريفير": "reflex_xy.registry.FigureRegistry.sweep_forever",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_سيليكت": "reflex_xy.registry.FigureRegistry.select",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_ضبط_عرض": "reflex_xy.registry.FigureRegistry.set_view",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_عند_بوبليش": "reflex_xy.registry.FigureRegistry.on_publish",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_عند_بوش": "reflex_xy.registry.FigureRegistry.on_push",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_عند_خطأ": "reflex_xy.registry.FigureRegistry.on_error",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_فينيش_ريبويلد": "reflex_xy.registry.FigureRegistry.finish_rebuild",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_هل_كورينت": "reflex_xy.registry.FigureRegistry.is_current",
    "ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_ونسوبسكريب": "reflex_xy.registry.FigureRegistry.unsubscribe",
    "ريفليكس_كسي_ريجيستري_فيجور_ينتري": "reflex_xy.registry.FigureEntry",
    "ريفليكس_كسي_ريجيستري_فيجور_ينتري_تاوتش": "reflex_xy.registry.FigureEntry.touch",
    "ريفليكس_كسي_ريجيستري_كولومن_ينتري": "reflex_xy.registry.ColumnEntry",
    "ريفليكس_كسي_ريجيستري_كولومن_ينتري_تاوتش": "reflex_xy.registry.ColumnEntry.touch",
    "ريفليكس_كسي_ريجيستير": "reflex_xy.register",
    "ريفليكس_كسي_ريليس": "reflex_xy.release",
    "ريفليكس_كسي_سيليكتيونس_ريسولف_سيليكتيون": "reflex_xy.selections.resolve_selection",
    "ريفليكس_كسي_ناميسباك_XY_ناميسباك": "reflex_xy.namespace.XYNamespace",
    "ريفليكس_كسي_ناميسباك_XY_ناميسباك_برودكاست_بيلود": "reflex_xy.namespace.XYNamespace.broadcast_payload",
    "ريفليكس_كسي_ناميسباك_XY_ناميسباك_برودكاست_خطأ": "reflex_xy.namespace.XYNamespace.broadcast_error",
    "ريفليكس_كسي_ناميسباك_XY_ناميسباك_برودكاست_ميساج": "reflex_xy.namespace.XYNamespace.broadcast_message",
    "ريفليكس_كسي_ناميسباك_XY_ناميسباك_عند_ديسكونيكت": "reflex_xy.namespace.XYNamespace.on_disconnect",
    "ريفليكس_كسي_ناميسباك_XY_ناميسباك_عند_سوب": "reflex_xy.namespace.XYNamespace.on_sub",
    "ريفليكس_كسي_ناميسباك_XY_ناميسباك_عند_كونيكت": "reflex_xy.namespace.XYNamespace.on_connect",
    "ريفليكس_كسي_ناميسباك_XY_ناميسباك_عند_مسج": "reflex_xy.namespace.XYNamespace.on_msg",
    "ريفليكس_كسي_ناميسباك_XY_ناميسباك_عند_ونسوب": "reflex_xy.namespace.XYNamespace.on_unsub",
    "ريفليكس_كسي_يفينتس_بوينت_بيانات": "reflex_xy.events.PointData",
    "ريفليكس_كسي_يفينتس_بوينت_كليك_يفينت": "reflex_xy.events.PointClickEvent",
    "ريفليكس_كسي_يفينتس_بوينت_هوفير_يفينت": "reflex_xy.events.PointHoverEvent",
    "ريفليكس_كسي_يفينتس_بيانات_باوندس": "reflex_xy.events.DataBounds",
    "ريفليكس_كسي_يفينتس_سكرين_بوينت": "reflex_xy.events.ScreenPoint",
    "ريفليكس_كسي_يفينتس_سيليكت_نهاية_يفينت": "reflex_xy.events.SelectEndEvent",
    "ريفليكس_كسي_يفينتس_سيليكتيون_بيلود": "reflex_xy.events.SelectionPayload",
    "ريفليكس_كسي_يفينتس_عرض_تشانج_يفينت": "reflex_xy.events.ViewChangeEvent",
    "ريفليكس_كسي_يفينتس_كانونيكال_رو_يد_جمّع": "reflex_xy.events.CanonicalRowIdGroup",
    "ريفليكس_كسي_يفينتس_موديفيرس": "reflex_xy.events.Modifiers",
    "ريفليكس_كسي_ينلين": "reflex_xy.inline",
}

XY_CONSTS = {
    "ريفليكس_كسي_TYPE_تشيكينج": "reflex_xy.TYPE_CHECKING",
    "ريفليكس_كسي_اسيتس_غلاف_TAG": "reflex_xy.assets.WRAPPER_TAG",
    "ريفليكس_كسي_بلان_PLAN_فيرسيون": "reflex_xy.plan.PLAN_VERSION",
    "ريفليكس_كسي_بيلود_اسيت_ASSET_سوبدير": "reflex_xy.payload_asset.ASSET_SUBDIR",
    "ريفليكس_كسي_توكينس_PROBE_ATTR": "reflex_xy.tokens.PROBE_ATTR",
    "ريفليكس_كسي_توكينس_بويلدير_ATTR": "reflex_xy.tokens.BUILDER_ATTR",
    "ريفليكس_كسي_ريجيستري_TYPE_تشيكينج": "reflex_xy.registry.TYPE_CHECKING",
    "ريفليكس_كسي_ريجيستري_افتراضي_TTL_ثوانٍ": "reflex_xy.registry.DEFAULT_TTL_SECONDS",
    "ريفليكس_كسي_ناميسباك_TYPE_تشيكينج": "reflex_xy.namespace.TYPE_CHECKING",
    "ريفليكس_كسي_ناميسباك_XY_ناميسباك_2": "reflex_xy.namespace.XY_NAMESPACE",
}

IMPORT_MODULES = ['reflex_xy', 'reflex_xy.assets', 'reflex_xy.events', 'reflex_xy.namespace', 'reflex_xy.payload_asset', 'reflex_xy.plan', 'reflex_xy.registry', 'reflex_xy.selections', 'reflex_xy.tokens']
IMPORT_CHECK = r"(?<![\w.])(?:reflex_xy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XY_HELP = [
    "# xy - مكتبة reflex_xy للغة APL",
]

_XY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XY_CONSTS:
        return XY_CONSTS[word]
    if word in XY_FUNCS:
        return XY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XY_TOKEN.sub(_xy_replace, text)
