Last updated: 2026-12-07

# مكتبة xy للغة APL

مكتبة reflex_xy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `reflex_xy`.

## التثبيت

```
عمار مكتبة تحميل xy
```

أو من داخل مشروعك:

```apl
استورد reflex_xy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `reflex_xy`، فلازم تكون متسطبة:

```
pip install xy
```

## الكلمات اللي بتضيفها

**92 عنصراً عربياً** (الدوال: 82، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريفليكس_كسي_اسيتس_ريجيستير` | `reflex_xy.assets.register` | دالة |
| `ريفليكس_كسي_بلان_بلان_بيند_خطأ` | `reflex_xy.plan.PlanBindError` | دالة |
| `ريفليكس_كسي_بلان_بلان_خطأ` | `reflex_xy.plan.PlanError` | دالة |
| `ريفليكس_كسي_بلان_بلان_من` | `reflex_xy.plan.plan_of` | دالة |
| `ريفليكس_كسي_بلان_بلان_ميس_خطأ` | `reflex_xy.plan.PlanMissError` | دالة |
| `ريفليكس_كسي_بلان_بويلد_بلان` | `reflex_xy.plan.build_plan` | دالة |
| `ريفليكس_كسي_بلان_تشارت_بلان` | `reflex_xy.plan.ChartPlan` | دالة |
| `ريفليكس_كسي_بلان_تشارت_بلان_بيند` | `reflex_xy.plan.ChartPlan.bind` | دالة |
| `ريفليكس_كسي_بلان_تشارت_بلان_تشارت` | `reflex_xy.plan.ChartPlan.chart` | دالة |
| `ريفليكس_كسي_بلان_ريجيستير_بلان` | `reflex_xy.plan.register_plan` | دالة |
| `ريفليكس_كسي_بلان_ريسيت_بلانس_فور_تيستس` | `reflex_xy.plan.reset_plans_for_tests` | دالة |
| `ريفليكس_كسي_بلان_ريكوير_بلان` | `reflex_xy.plan.require_plan` | دالة |
| `ريفليكس_كسي_بيلود_اسيت_بيلود_اسيت` | `reflex_xy.payload_asset.payload_asset` | دالة |
| `ريفليكس_كسي_توكينس_بارس_بلان_توكين` | `reflex_xy.tokens.parse_plan_token` | دالة |
| `ريفليكس_كسي_توكينس_بارس_توكين` | `reflex_xy.tokens.parse_token` | دالة |
| `ريفليكس_كسي_توكينس_بارسيد_بلان_توكين` | `reflex_xy.tokens.ParsedPlanToken` | دالة |
| `ريفليكس_كسي_توكينس_بارسيد_توكين` | `reflex_xy.tokens.ParsedToken` | دالة |
| `ريفليكس_كسي_توكينس_بويلد_بلان_توكين` | `reflex_xy.tokens.build_plan_token` | دالة |
| `ريفليكس_كسي_توكينس_بويلد_بيانات_توكين` | `reflex_xy.tokens.build_data_token` | دالة |
| `ريفليكس_كسي_توكينس_بويلد_حالة_توكين` | `reflex_xy.tokens.build_state_token` | دالة |
| `ريفليكس_كسي_توكينس_بويلدير_من` | `reflex_xy.tokens.builder_of` | دالة |
| `ريفليكس_كسي_ريجيستري_ريسيت_ريجيستري_فور_تيستس` | `reflex_xy.registry.reset_registry_for_tests` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري` | `reflex_xy.registry.FigureRegistry` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_ألحق` | `reflex_xy.registry.FigureRegistry.append` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_اتاتش_لوب` | `reflex_xy.registry.FigureRegistry.attach_loop` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_احذف_يف_كورينت` | `reflex_xy.registry.FigureRegistry.remove_if_current` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_امسح_سيليكتيون` | `reflex_xy.registry.FigureRegistry.clear_selection` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_بداية_ريبويلد` | `reflex_xy.registry.FigureRegistry.begin_rebuild` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_بوبليش` | `reflex_xy.registry.FigureRegistry.publish` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_بوبليش_كولومنس` | `reflex_xy.registry.FigureRegistry.publish_columns` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_بوبليش_يف_ميسينج` | `reflex_xy.registry.FigureRegistry.publish_if_missing` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_بوش_عرض_ميساج` | `reflex_xy.registry.FigureRegistry.push_view_message` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_بومب` | `reflex_xy.registry.FigureRegistry.bump` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_بيند_بلان` | `reflex_xy.registry.FigureRegistry.bind_plan` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_توكينس` | `reflex_xy.registry.FigureRegistry.tokens` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_جلب` | `reflex_xy.registry.FigureRegistry.get` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_جلب_كولومنس` | `reflex_xy.registry.FigureRegistry.get_columns` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_جلب_ويث_ريبويلد_جوارد` | `reflex_xy.registry.FigureRegistry.get_with_rebuild_guard` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_ديسكونيكت` | `reflex_xy.registry.FigureRegistry.disconnect` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_ريجيستير` | `reflex_xy.registry.FigureRegistry.register` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_ريسيت_عرض` | `reflex_xy.registry.FigureRegistry.reset_view` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_ريليس` | `reflex_xy.registry.FigureRegistry.release` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_ريليس_كولومنس` | `reflex_xy.registry.FigureRegistry.release_columns` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_ستشيدول_برودكاست` | `reflex_xy.registry.FigureRegistry.schedule_broadcast` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_سوبسكريب` | `reflex_xy.registry.FigureRegistry.subscribe` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_سويب` | `reflex_xy.registry.FigureRegistry.sweep` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_سويب_فوريفير` | `reflex_xy.registry.FigureRegistry.sweep_forever` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_سيليكت` | `reflex_xy.registry.FigureRegistry.select` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_ضبط_عرض` | `reflex_xy.registry.FigureRegistry.set_view` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_عند_بوبليش` | `reflex_xy.registry.FigureRegistry.on_publish` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_عند_بوش` | `reflex_xy.registry.FigureRegistry.on_push` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_عند_خطأ` | `reflex_xy.registry.FigureRegistry.on_error` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_فينيش_ريبويلد` | `reflex_xy.registry.FigureRegistry.finish_rebuild` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_هل_كورينت` | `reflex_xy.registry.FigureRegistry.is_current` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ريجيستري_ونسوبسكريب` | `reflex_xy.registry.FigureRegistry.unsubscribe` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ينتري` | `reflex_xy.registry.FigureEntry` | دالة |
| `ريفليكس_كسي_ريجيستري_فيجور_ينتري_تاوتش` | `reflex_xy.registry.FigureEntry.touch` | دالة |
| `ريفليكس_كسي_ريجيستري_كولومن_ينتري` | `reflex_xy.registry.ColumnEntry` | دالة |
| `ريفليكس_كسي_ريجيستري_كولومن_ينتري_تاوتش` | `reflex_xy.registry.ColumnEntry.touch` | دالة |
| `ريفليكس_كسي_ريجيستير` | `reflex_xy.register` | دالة |
| `ريفليكس_كسي_ريليس` | `reflex_xy.release` | دالة |
| `ريفليكس_كسي_سيليكتيونس_ريسولف_سيليكتيون` | `reflex_xy.selections.resolve_selection` | دالة |
| `ريفليكس_كسي_ناميسباك_XY_ناميسباك` | `reflex_xy.namespace.XYNamespace` | دالة |
| `ريفليكس_كسي_ناميسباك_XY_ناميسباك_برودكاست_بيلود` | `reflex_xy.namespace.XYNamespace.broadcast_payload` | دالة |
| `ريفليكس_كسي_ناميسباك_XY_ناميسباك_برودكاست_خطأ` | `reflex_xy.namespace.XYNamespace.broadcast_error` | دالة |
| `ريفليكس_كسي_ناميسباك_XY_ناميسباك_برودكاست_ميساج` | `reflex_xy.namespace.XYNamespace.broadcast_message` | دالة |
| `ريفليكس_كسي_ناميسباك_XY_ناميسباك_عند_ديسكونيكت` | `reflex_xy.namespace.XYNamespace.on_disconnect` | دالة |
| `ريفليكس_كسي_ناميسباك_XY_ناميسباك_عند_سوب` | `reflex_xy.namespace.XYNamespace.on_sub` | دالة |
| `ريفليكس_كسي_ناميسباك_XY_ناميسباك_عند_كونيكت` | `reflex_xy.namespace.XYNamespace.on_connect` | دالة |
| `ريفليكس_كسي_ناميسباك_XY_ناميسباك_عند_مسج` | `reflex_xy.namespace.XYNamespace.on_msg` | دالة |
| `ريفليكس_كسي_ناميسباك_XY_ناميسباك_عند_ونسوب` | `reflex_xy.namespace.XYNamespace.on_unsub` | دالة |
| `ريفليكس_كسي_يفينتس_بوينت_بيانات` | `reflex_xy.events.PointData` | دالة |
| `ريفليكس_كسي_يفينتس_بوينت_كليك_يفينت` | `reflex_xy.events.PointClickEvent` | دالة |
| `ريفليكس_كسي_يفينتس_بوينت_هوفير_يفينت` | `reflex_xy.events.PointHoverEvent` | دالة |
| `ريفليكس_كسي_يفينتس_بيانات_باوندس` | `reflex_xy.events.DataBounds` | دالة |
| `ريفليكس_كسي_يفينتس_سكرين_بوينت` | `reflex_xy.events.ScreenPoint` | دالة |
| `ريفليكس_كسي_يفينتس_سيليكت_نهاية_يفينت` | `reflex_xy.events.SelectEndEvent` | دالة |
| `ريفليكس_كسي_يفينتس_سيليكتيون_بيلود` | `reflex_xy.events.SelectionPayload` | دالة |
| `ريفليكس_كسي_يفينتس_عرض_تشانج_يفينت` | `reflex_xy.events.ViewChangeEvent` | دالة |
| `ريفليكس_كسي_يفينتس_كانونيكال_رو_يد_جمّع` | `reflex_xy.events.CanonicalRowIdGroup` | دالة |
| `ريفليكس_كسي_يفينتس_موديفيرس` | `reflex_xy.events.Modifiers` | دالة |
| `ريفليكس_كسي_ينلين` | `reflex_xy.inline` | دالة |
| `ريفليكس_كسي_TYPE_تشيكينج` | `reflex_xy.TYPE_CHECKING` | ثابت |
| `ريفليكس_كسي_اسيتس_غلاف_TAG` | `reflex_xy.assets.WRAPPER_TAG` | ثابت |
| `ريفليكس_كسي_بلان_PLAN_فيرسيون` | `reflex_xy.plan.PLAN_VERSION` | ثابت |
| `ريفليكس_كسي_بيلود_اسيت_ASSET_سوبدير` | `reflex_xy.payload_asset.ASSET_SUBDIR` | ثابت |
| `ريفليكس_كسي_توكينس_PROBE_ATTR` | `reflex_xy.tokens.PROBE_ATTR` | ثابت |
| `ريفليكس_كسي_توكينس_بويلدير_ATTR` | `reflex_xy.tokens.BUILDER_ATTR` | ثابت |
| `ريفليكس_كسي_ريجيستري_TYPE_تشيكينج` | `reflex_xy.registry.TYPE_CHECKING` | ثابت |
| `ريفليكس_كسي_ريجيستري_افتراضي_TTL_ثوانٍ` | `reflex_xy.registry.DEFAULT_TTL_SECONDS` | ثابت |
| `ريفليكس_كسي_ناميسباك_TYPE_تشيكينج` | `reflex_xy.namespace.TYPE_CHECKING` | ثابت |
| `ريفليكس_كسي_ناميسباك_XY_ناميسباك_2` | `reflex_xy.namespace.XY_NAMESPACE` | ثابت |
