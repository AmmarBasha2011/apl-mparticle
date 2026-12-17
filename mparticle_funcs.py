"""مولّد تلقائياً — مكتبة mparticle لـ APL.

مكتبة mparticle للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mparticle، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MPARTICLE_FUNCS = {
    "مبارتيكل_ابي_كلينت_ابي_كلينت": "mparticle.api_client.ApiClient",
    "مبارتيكل_ابي_كلينت_ابي_كلينت_إلى_مسار_قيمة": "mparticle.api_client.ApiClient.to_path_value",
    "مبارتيكل_ابي_كلينت_ابي_كلينت_استدعاء_ابي": "mparticle.api_client.ApiClient.call_api",
    "مبارتيكل_ابي_كلينت_ابي_كلينت_بريبار_بوست_باراميتيرس": "mparticle.api_client.ApiClient.prepare_post_parameters",
    "مبارتيكل_ابي_كلينت_ابي_كلينت_حدّث_بارامس_فور_اوث": "mparticle.api_client.ApiClient.update_params_for_auth",
    "مبارتيكل_ابي_كلينت_ابي_كلينت_ديسيرياليز": "mparticle.api_client.ApiClient.deserialize",
    "مبارتيكل_ابي_كلينت_ابي_كلينت_ريكويست": "mparticle.api_client.ApiClient.request",
    "مبارتيكل_ابي_كلينت_ابي_كلينت_سانيتيز_فور_سيرياليزاتيون": "mparticle.api_client.ApiClient.sanitize_for_serialization",
    "مبارتيكل_ابي_كلينت_ابي_كلينت_سيليكت_هيدير_اكسيبت": "mparticle.api_client.ApiClient.select_header_accept",
    "مبارتيكل_ابي_كلينت_ابي_كلينت_سيليكت_هيدير_كونتينت_نوع": "mparticle.api_client.ApiClient.select_header_content_type",
    "مبارتيكل_ابي_كلينت_ابي_كلينت_ضبط_افتراضي_هيدير": "mparticle.api_client.ApiClient.set_default_header",
    "مبارتيكل_ابي_كلينت_ابي_كلينت_فاليدات_اتريبوت_باج_قيم": "mparticle.api_client.ApiClient.validate_attribute_bag_values",
    "مبارتيكل_ابيس_يفينتس_ابي_يفينتس_ابي": "mparticle.apis.events_api.EventsApi",
    "مبارتيكل_ابيس_يفينتس_ابي_يفينتس_ابي_بولك_وبلود_يفينتس": "mparticle.apis.events_api.EventsApi.bulk_upload_events",
    "مبارتيكل_ابيس_يفينتس_ابي_يفينتس_ابي_بولك_وبلود_يفينتس_ويث_هتب_معلومات": "mparticle.apis.events_api.EventsApi.bulk_upload_events_with_http_info",
    "مبارتيكل_ابيس_يفينتس_ابي_يفينتس_ابي_وبلود_يفينتس": "mparticle.apis.events_api.EventsApi.upload_events",
    "مبارتيكل_ابيس_يفينتس_ابي_يفينتس_ابي_وبلود_يفينتس_ويث_هتب_معلومات": "mparticle.apis.events_api.EventsApi.upload_events_with_http_info",
    "مبارتيكل_ريست_REST_ريسبونس": "mparticle.rest.RESTResponse",
    "مبارتيكل_ريست_REST_ريسبونس_جيثيدير": "mparticle.rest.RESTResponse.getheader",
    "مبارتيكل_ريست_REST_ريسبونس_جيثيديرس": "mparticle.rest.RESTResponse.getheaders",
    "مبارتيكل_ريست_REST_كلينت_وبجيكت": "mparticle.rest.RESTClientObject",
    "مبارتيكل_ريست_REST_كلينت_وبجيكت_GET": "mparticle.rest.RESTClientObject.GET",
    "مبارتيكل_ريست_REST_كلينت_وبجيكت_HEAD": "mparticle.rest.RESTClientObject.HEAD",
    "مبارتيكل_ريست_REST_كلينت_وبجيكت_PATCH": "mparticle.rest.RESTClientObject.PATCH",
    "مبارتيكل_ريست_REST_كلينت_وبجيكت_POST": "mparticle.rest.RESTClientObject.POST",
    "مبارتيكل_ريست_REST_كلينت_وبجيكت_PUT": "mparticle.rest.RESTClientObject.PUT",
    "مبارتيكل_ريست_REST_كلينت_وبجيكت_احذف": "mparticle.rest.RESTClientObject.DELETE",
    "مبارتيكل_ريست_REST_كلينت_وبجيكت_خيارات": "mparticle.rest.RESTClientObject.OPTIONS",
    "مبارتيكل_ريست_REST_كلينت_وبجيكت_ريكويست": "mparticle.rest.RESTClientObject.request",
    "مبارتيكل_ريست_ابي_استثناء": "mparticle.rest.ApiException",
    "مبارتيكل_كونفيجوراتيون_كونفيجوراتيون": "mparticle.configuration.Configuration",
    "مبارتيكل_كونفيجوراتيون_كونفيجوراتيون_إلى_ديبوج_ريبورت": "mparticle.configuration.Configuration.to_debug_report",
    "مبارتيكل_كونفيجوراتيون_كونفيجوراتيون_اوث_سيتينجس": "mparticle.configuration.Configuration.auth_settings",
    "مبارتيكل_كونفيجوراتيون_كونفيجوراتيون_جلب_ابي_مفتاح_ويث_بريفيكس": "mparticle.configuration.Configuration.get_api_key_with_prefix",
    "مبارتيكل_كونفيجوراتيون_كونفيجوراتيون_جلب_باسيك_اوث_توكين": "mparticle.configuration.Configuration.get_basic_auth_token",
    "مبارتيكل_موديلس_أول_شغّل_يفينت_أول_شغّل_يفينت": "mparticle.models.first_run_event.FirstRunEvent",
    "مبارتيكل_موديلس_أول_شغّل_يفينت_أول_شغّل_يفينت_إلى_قاموس": "mparticle.models.first_run_event.FirstRunEvent.to_dict",
    "مبارتيكل_موديلس_أول_شغّل_يفينت_أول_شغّل_يفينت_إلى_نص": "mparticle.models.first_run_event.FirstRunEvent.to_str",
    "مبارتيكل_موديلس_اب_يفينت_اب_يفينت": "mparticle.models.app_event.AppEvent",
    "مبارتيكل_موديلس_اب_يفينت_اب_يفينت_إلى_قاموس": "mparticle.models.app_event.AppEvent.to_dict",
    "مبارتيكل_موديلس_اب_يفينت_اب_يفينت_إلى_نص": "mparticle.models.app_event.AppEvent.to_str",
    "مبارتيكل_موديلس_اب_يفينت_اب_يفينت_إنشاء_اتريبوتيون_احذف_يفينت": "mparticle.models.app_event.AppEvent.create_attribution_delete_event",
    "مبارتيكل_موديلس_اب_يفينت_اب_يفينت_إنشاء_اتريبوتيون_يفينت": "mparticle.models.app_event.AppEvent.create_attribution_event",
    "مبارتيكل_موديلس_ابليكاتيون_حالة_ترانسيتيون_يفينت_ابليكاتيون_حالة_ترانسيتيون_يفينت": "mparticle.models.application_state_transition_event.ApplicationStateTransitionEvent",
    "مبارتيكل_موديلس_ابليكاتيون_حالة_ترانسيتيون_يفينت_ابليكاتيون_حالة_ترانسيتيون_يفينت_إلى_قاموس": "mparticle.models.application_state_transition_event.ApplicationStateTransitionEvent.to_dict",
    "مبارتيكل_موديلس_ابليكاتيون_حالة_ترانسيتيون_يفينت_ابليكاتيون_حالة_ترانسيتيون_يفينت_إلى_نص": "mparticle.models.application_state_transition_event.ApplicationStateTransitionEvent.to_str",
    "مبارتيكل_موديلس_ابليكاتيون_حالة_ترانسيتيون_يفينت_ابليكاتيون_حالة_ترانسيتيون_يفينت_إنشاء_باكجراوند_يفينت": "mparticle.models.application_state_transition_event.ApplicationStateTransitionEvent.create_background_event",
    "مبارتيكل_موديلس_ابليكاتيون_حالة_ترانسيتيون_يفينت_ابليكاتيون_حالة_ترانسيتيون_يفينت_إنشاء_فوريجراوند_يفينت": "mparticle.models.application_state_transition_event.ApplicationStateTransitionEvent.create_foreground_event",
    "مبارتيكل_موديلس_ابليكاتيون_حالة_ترانسيتيون_يفينت_ابليكاتيون_حالة_ترانسيتيون_يفينت_إنشاء_وبجراد_يفينت": "mparticle.models.application_state_transition_event.ApplicationStateTransitionEvent.create_upgrade_event",
    "مبارتيكل_موديلس_ابليكاتيون_حالة_ترانسيتيون_يفينت_ابليكاتيون_حالة_ترانسيتيون_يفينت_إنشاء_ينستال_يفينت": "mparticle.models.application_state_transition_event.ApplicationStateTransitionEvent.create_install_event",
    "مبارتيكل_موديلس_ابليكاتيون_ينفورماتيون_ابليكاتيون_ينفورماتيون": "mparticle.models.application_information.ApplicationInformation",
    "مبارتيكل_موديلس_ابليكاتيون_ينفورماتيون_ابليكاتيون_ينفورماتيون_إلى_قاموس": "mparticle.models.application_information.ApplicationInformation.to_dict",
    "مبارتيكل_موديلس_ابليكاتيون_ينفورماتيون_ابليكاتيون_ينفورماتيون_إلى_نص": "mparticle.models.application_information.ApplicationInformation.to_str",
    "مبارتيكل_موديلس_ابي_ريسبونس_ابي_ريسبونس": "mparticle.models.api_response.ApiResponse",
    "مبارتيكل_موديلس_ابي_ريسبونس_ابي_ريسبونس_إلى_قاموس": "mparticle.models.api_response.ApiResponse.to_dict",
    "مبارتيكل_موديلس_ابي_ريسبونس_ابي_ريسبونس_إلى_نص": "mparticle.models.api_response.ApiResponse.to_str",
    "مبارتيكل_موديلس_ابي_ريسبونس_يرورس_ابي_ريسبونس_يرورس": "mparticle.models.api_response_errors.ApiResponseErrors",
    "مبارتيكل_موديلس_ابي_ريسبونس_يرورس_ابي_ريسبونس_يرورس_إلى_قاموس": "mparticle.models.api_response_errors.ApiResponseErrors.to_dict",
    "مبارتيكل_موديلس_ابي_ريسبونس_يرورس_ابي_ريسبونس_يرورس_إلى_نص": "mparticle.models.api_response_errors.ApiResponseErrors.to_str",
    "مبارتيكل_موديلس_اتريبوتيون_معلومات_اتريبوتيون_معلومات": "mparticle.models.attribution_info.AttributionInfo",
    "مبارتيكل_موديلس_اتريبوتيون_معلومات_اتريبوتيون_معلومات_إلى_قاموس": "mparticle.models.attribution_info.AttributionInfo.to_dict",
    "مبارتيكل_موديلس_اتريبوتيون_معلومات_اتريبوتيون_معلومات_إلى_نص": "mparticle.models.attribution_info.AttributionInfo.to_str",
    "مبارتيكل_موديلس_باتش_باتش": "mparticle.models.batch.Batch",
    "مبارتيكل_موديلس_باتش_باتش_إلى_قاموس": "mparticle.models.batch.Batch.to_dict",
    "مبارتيكل_موديلس_باتش_باتش_إلى_نص": "mparticle.models.batch.Batch.to_str",
    "مبارتيكل_موديلس_باتش_كونتيكست_باتش_كونتيكست": "mparticle.models.batch_context.BatchContext",
    "مبارتيكل_موديلس_باتش_كونتيكست_باتش_كونتيكست_إلى_قاموس": "mparticle.models.batch_context.BatchContext.to_dict",
    "مبارتيكل_موديلس_باتش_كونتيكست_باتش_كونتيكست_إلى_نص": "mparticle.models.batch_context.BatchContext.to_str",
    "مبارتيكل_موديلس_بروفيل_يفينت_بروفيل_يفينت": "mparticle.models.profile_event.ProfileEvent",
    "مبارتيكل_موديلس_بروفيل_يفينت_بروفيل_يفينت_إلى_قاموس": "mparticle.models.profile_event.ProfileEvent.to_dict",
    "مبارتيكل_موديلس_بروفيل_يفينت_بروفيل_يفينت_إلى_نص": "mparticle.models.profile_event.ProfileEvent.to_str",
    "مبارتيكل_موديلس_بروموتيون_اكتيون_بروموتيون_اكتيون": "mparticle.models.promotion_action.PromotionAction",
    "مبارتيكل_موديلس_بروموتيون_اكتيون_بروموتيون_اكتيون_إلى_قاموس": "mparticle.models.promotion_action.PromotionAction.to_dict",
    "مبارتيكل_موديلس_بروموتيون_اكتيون_بروموتيون_اكتيون_إلى_نص": "mparticle.models.promotion_action.PromotionAction.to_str",
    "مبارتيكل_موديلس_بروموتيون_بروموتيون": "mparticle.models.promotion.Promotion",
    "مبارتيكل_موديلس_بروموتيون_بروموتيون_إلى_قاموس": "mparticle.models.promotion.Promotion.to_dict",
    "مبارتيكل_موديلس_بروموتيون_بروموتيون_إلى_نص": "mparticle.models.promotion.Promotion.to_str",
    "مبارتيكل_موديلس_بريدكرومب_يفينت_بريدكرومب_يفينت": "mparticle.models.breadcrumb_event.BreadcrumbEvent",
    "مبارتيكل_موديلس_بريدكرومب_يفينت_بريدكرومب_يفينت_إلى_قاموس": "mparticle.models.breadcrumb_event.BreadcrumbEvent.to_dict",
    "مبارتيكل_موديلس_بريدكرومب_يفينت_بريدكرومب_يفينت_إلى_نص": "mparticle.models.breadcrumb_event.BreadcrumbEvent.to_str",
    "مبارتيكل_موديلس_بوش_ريجيستراتيون_يفينت_بوش_ريجيستراتيون_يفينت": "mparticle.models.push_registration_event.PushRegistrationEvent",
    "مبارتيكل_موديلس_بوش_ريجيستراتيون_يفينت_بوش_ريجيستراتيون_يفينت_إلى_قاموس": "mparticle.models.push_registration_event.PushRegistrationEvent.to_dict",
    "مبارتيكل_موديلس_بوش_ريجيستراتيون_يفينت_بوش_ريجيستراتيون_يفينت_إلى_نص": "mparticle.models.push_registration_event.PushRegistrationEvent.to_str",
    "مبارتيكل_موديلس_بوش_ميساج_يفينت_بوش_ميساج_يفينت": "mparticle.models.push_message_event.PushMessageEvent",
    "مبارتيكل_موديلس_بوش_ميساج_يفينت_بوش_ميساج_يفينت_إلى_قاموس": "mparticle.models.push_message_event.PushMessageEvent.to_dict",
    "مبارتيكل_موديلس_بوش_ميساج_يفينت_بوش_ميساج_يفينت_إلى_نص": "mparticle.models.push_message_event.PushMessageEvent.to_str",
    "مبارتيكل_موديلس_بيانات_بلان_كونتيكست_بيانات_بلان_كونتيكست": "mparticle.models.data_plan_context.DataPlanContext",
    "مبارتيكل_موديلس_بيانات_بلان_كونتيكست_بيانات_بلان_كونتيكست_إلى_قاموس": "mparticle.models.data_plan_context.DataPlanContext.to_dict",
    "مبارتيكل_موديلس_بيانات_بلان_كونتيكست_بيانات_بلان_كونتيكست_إلى_نص": "mparticle.models.data_plan_context.DataPlanContext.to_str",
    "مبارتيكل_موديلس_جدبر_كونسينت_حالة_GDPR_كونسينت_حالة": "mparticle.models.gdpr_consent_state.GDPRConsentState",
    "مبارتيكل_موديلس_جدبر_كونسينت_حالة_GDPR_كونسينت_حالة_إلى_قاموس": "mparticle.models.gdpr_consent_state.GDPRConsentState.to_dict",
    "مبارتيكل_موديلس_جدبر_كونسينت_حالة_GDPR_كونسينت_حالة_إلى_نص": "mparticle.models.gdpr_consent_state.GDPRConsentState.to_str",
    "مبارتيكل_موديلس_جيو_لوكاتيون_جيو_لوكاتيون": "mparticle.models.geo_location.GeoLocation",
    "مبارتيكل_موديلس_جيو_لوكاتيون_جيو_لوكاتيون_إلى_قاموس": "mparticle.models.geo_location.GeoLocation.to_dict",
    "مبارتيكل_موديلس_جيو_لوكاتيون_جيو_لوكاتيون_إلى_نص": "mparticle.models.geo_location.GeoLocation.to_str",
    "مبارتيكل_موديلس_ديفيك_كورينت_حالة_ديفيك_كورينت_حالة": "mparticle.models.device_current_state.DeviceCurrentState",
    "مبارتيكل_موديلس_ديفيك_كورينت_حالة_ديفيك_كورينت_حالة_إلى_قاموس": "mparticle.models.device_current_state.DeviceCurrentState.to_dict",
    "مبارتيكل_موديلس_ديفيك_كورينت_حالة_ديفيك_كورينت_حالة_إلى_نص": "mparticle.models.device_current_state.DeviceCurrentState.to_str",
    "مبارتيكل_موديلس_ديفيك_ينفورماتيون_ديفيك_ينفورماتيون": "mparticle.models.device_information.DeviceInformation",
    "مبارتيكل_موديلس_ديفيك_ينفورماتيون_ديفيك_ينفورماتيون_إلى_قاموس": "mparticle.models.device_information.DeviceInformation.to_dict",
    "مبارتيكل_موديلس_ديفيك_ينفورماتيون_ديفيك_ينفورماتيون_إلى_نص": "mparticle.models.device_information.DeviceInformation.to_str",
    "مبارتيكل_موديلس_ديفيك_ينفورماتيون_ديفيك_ينفورماتيون_فاليدات_UUID": "mparticle.models.device_information.DeviceInformation.validateUUID",
    "مبارتيكل_موديلس_ساورك_ينفورماتيون_ساورك_ينفورماتيون": "mparticle.models.source_information.SourceInformation",
    "مبارتيكل_موديلس_ساورك_ينفورماتيون_ساورك_ينفورماتيون_إلى_قاموس": "mparticle.models.source_information.SourceInformation.to_dict",
    "مبارتيكل_موديلس_ساورك_ينفورماتيون_ساورك_ينفورماتيون_إلى_نص": "mparticle.models.source_information.SourceInformation.to_str",
    "مبارتيكل_موديلس_سكرين_عرض_يفينت_سكرين_عرض_يفينت": "mparticle.models.screen_view_event.ScreenViewEvent",
    "مبارتيكل_موديلس_سكرين_عرض_يفينت_سكرين_عرض_يفينت_إلى_قاموس": "mparticle.models.screen_view_event.ScreenViewEvent.to_dict",
    "مبارتيكل_موديلس_سكرين_عرض_يفينت_سكرين_عرض_يفينت_إلى_نص": "mparticle.models.screen_view_event.ScreenViewEvent.to_str",
    "مبارتيكل_موديلس_سيسيون_بدء_يفينت_سيسيون_بدء_يفينت": "mparticle.models.session_start_event.SessionStartEvent",
    "مبارتيكل_موديلس_سيسيون_بدء_يفينت_سيسيون_بدء_يفينت_إلى_قاموس": "mparticle.models.session_start_event.SessionStartEvent.to_dict",
    "مبارتيكل_موديلس_سيسيون_بدء_يفينت_سيسيون_بدء_يفينت_إلى_نص": "mparticle.models.session_start_event.SessionStartEvent.to_str",
    "مبارتيكل_موديلس_سيسيون_نهاية_يفينت_سيسيون_نهاية_يفينت": "mparticle.models.session_end_event.SessionEndEvent",
    "مبارتيكل_موديلس_سيسيون_نهاية_يفينت_سيسيون_نهاية_يفينت_إلى_قاموس": "mparticle.models.session_end_event.SessionEndEvent.to_dict",
    "مبارتيكل_موديلس_سيسيون_نهاية_يفينت_سيسيون_نهاية_يفينت_إلى_نص": "mparticle.models.session_end_event.SessionEndEvent.to_str",
    "مبارتيكل_موديلس_شوبينج_كارت_شوبينج_كارت": "mparticle.models.shopping_cart.ShoppingCart",
    "مبارتيكل_موديلس_شوبينج_كارت_شوبينج_كارت_إلى_قاموس": "mparticle.models.shopping_cart.ShoppingCart.to_dict",
    "مبارتيكل_موديلس_شوبينج_كارت_شوبينج_كارت_إلى_نص": "mparticle.models.shopping_cart.ShoppingCart.to_str",
    "مبارتيكل_موديلس_ضرب_اكتيون_ضرب_اكتيون": "mparticle.models.product_action.ProductAction",
    "مبارتيكل_موديلس_ضرب_اكتيون_ضرب_اكتيون_إلى_قاموس": "mparticle.models.product_action.ProductAction.to_dict",
    "مبارتيكل_موديلس_ضرب_اكتيون_ضرب_اكتيون_إلى_نص": "mparticle.models.product_action.ProductAction.to_str",
    "مبارتيكل_موديلس_ضرب_ضرب": "mparticle.models.product.Product",
    "مبارتيكل_موديلس_ضرب_ضرب_إلى_قاموس": "mparticle.models.product.Product.to_dict",
    "مبارتيكل_موديلس_ضرب_ضرب_إلى_نص": "mparticle.models.product.Product.to_str",
    "مبارتيكل_موديلس_ضرب_يمبريسيون_ضرب_يمبريسيون": "mparticle.models.product_impression.ProductImpression",
    "مبارتيكل_موديلس_ضرب_يمبريسيون_ضرب_يمبريسيون_إلى_قاموس": "mparticle.models.product_impression.ProductImpression.to_dict",
    "مبارتيكل_موديلس_ضرب_يمبريسيون_ضرب_يمبريسيون_إلى_نص": "mparticle.models.product_impression.ProductImpression.to_str",
    "مبارتيكل_موديلس_كبا_كونسينت_حالة_CCPA_كونسينت_حالة": "mparticle.models.ccpa_consent_state.CCPAConsentState",
    "مبارتيكل_موديلس_كبا_كونسينت_حالة_CCPA_كونسينت_حالة_إلى_قاموس": "mparticle.models.ccpa_consent_state.CCPAConsentState.to_dict",
    "مبارتيكل_موديلس_كبا_كونسينت_حالة_CCPA_كونسينت_حالة_إلى_نص": "mparticle.models.ccpa_consent_state.CCPAConsentState.to_str",
    "مبارتيكل_موديلس_كراش_ريبورت_يفينت_كراش_ريبورت_يفينت": "mparticle.models.crash_report_event.CrashReportEvent",
    "مبارتيكل_موديلس_كراش_ريبورت_يفينت_كراش_ريبورت_يفينت_إلى_قاموس": "mparticle.models.crash_report_event.CrashReportEvent.to_dict",
    "مبارتيكل_موديلس_كراش_ريبورت_يفينت_كراش_ريبورت_يفينت_إلى_نص": "mparticle.models.crash_report_event.CrashReportEvent.to_str",
    "مبارتيكل_موديلس_كوميرك_يفينت_كوميرك_يفينت": "mparticle.models.commerce_event.CommerceEvent",
    "مبارتيكل_موديلس_كوميرك_يفينت_كوميرك_يفينت_إلى_قاموس": "mparticle.models.commerce_event.CommerceEvent.to_dict",
    "مبارتيكل_موديلس_كوميرك_يفينت_كوميرك_يفينت_إلى_نص": "mparticle.models.commerce_event.CommerceEvent.to_str",
    "مبارتيكل_موديلس_كونسينت_حالة_كونسينت_حالة": "mparticle.models.consent_state.ConsentState",
    "مبارتيكل_موديلس_كونسينت_حالة_كونسينت_حالة_إلى_قاموس": "mparticle.models.consent_state.ConsentState.to_dict",
    "مبارتيكل_موديلس_كونسينت_حالة_كونسينت_حالة_إلى_نص": "mparticle.models.consent_state.ConsentState.to_str",
    "مبارتيكل_موديلس_ميديا_معلومات_ميديا_معلومات": "mparticle.models.media_info.MediaInfo",
    "مبارتيكل_موديلس_ميديا_معلومات_ميديا_معلومات_إلى_قاموس": "mparticle.models.media_info.MediaInfo.to_dict",
    "مبارتيكل_موديلس_ميديا_معلومات_ميديا_معلومات_إلى_نص": "mparticle.models.media_info.MediaInfo.to_str",
    "مبارتيكل_موديلس_نيتورك_بيرفورمانك_يفينت_نيتورك_بيرفورمانك_يفينت": "mparticle.models.network_performance_event.NetworkPerformanceEvent",
    "مبارتيكل_موديلس_نيتورك_بيرفورمانك_يفينت_نيتورك_بيرفورمانك_يفينت_إلى_قاموس": "mparticle.models.network_performance_event.NetworkPerformanceEvent.to_dict",
    "مبارتيكل_موديلس_نيتورك_بيرفورمانك_يفينت_نيتورك_بيرفورمانك_يفينت_إلى_نص": "mparticle.models.network_performance_event.NetworkPerformanceEvent.to_str",
    "مبارتيكل_موديلس_وبت_اوت_يفينت_وبت_اوت_يفينت": "mparticle.models.opt_out_event.OptOutEvent",
    "مبارتيكل_موديلس_وبت_اوت_يفينت_وبت_اوت_يفينت_إلى_قاموس": "mparticle.models.opt_out_event.OptOutEvent.to_dict",
    "مبارتيكل_موديلس_وبت_اوت_يفينت_وبت_اوت_يفينت_إلى_نص": "mparticle.models.opt_out_event.OptOutEvent.to_str",
    "مبارتيكل_موديلس_وسير_اتريبوت_تشانج_يفينت_وسير_اتريبوت_تشانج_يفينت": "mparticle.models.user_attribute_change_event.UserAttributeChangeEvent",
    "مبارتيكل_موديلس_وسير_اتريبوت_تشانج_يفينت_وسير_اتريبوت_تشانج_يفينت_إلى_قاموس": "mparticle.models.user_attribute_change_event.UserAttributeChangeEvent.to_dict",
    "مبارتيكل_موديلس_وسير_اتريبوت_تشانج_يفينت_وسير_اتريبوت_تشانج_يفينت_إلى_نص": "mparticle.models.user_attribute_change_event.UserAttributeChangeEvent.to_str",
    "مبارتيكل_موديلس_وسير_يدينتيتيس_وسير_يدينتيتيس": "mparticle.models.user_identities.UserIdentities",
    "مبارتيكل_موديلس_وسير_يدينتيتيس_وسير_يدينتيتيس_إلى_قاموس": "mparticle.models.user_identities.UserIdentities.to_dict",
    "مبارتيكل_موديلس_وسير_يدينتيتيس_وسير_يدينتيتيس_إلى_نص": "mparticle.models.user_identities.UserIdentities.to_str",
    "مبارتيكل_موديلس_يفينت_أساس_يفينت_أساس": "mparticle.models.event_base.EventBase",
    "مبارتيكل_موديلس_يفينت_أساس_يفينت_أساس_إلى_قاموس": "mparticle.models.event_base.EventBase.to_dict",
    "مبارتيكل_موديلس_يفينت_أساس_يفينت_أساس_إلى_نص": "mparticle.models.event_base.EventBase.to_str",
    "مبارتيكل_موديلس_يفينت_بيانات_يفينت_بيانات": "mparticle.models.event_data.EventData",
    "مبارتيكل_موديلس_يفينت_بيانات_يفينت_بيانات_إلى_قاموس": "mparticle.models.event_data.EventData.to_dict",
    "مبارتيكل_موديلس_يفينت_بيانات_يفينت_بيانات_إلى_نص": "mparticle.models.event_data.EventData.to_str",
}

MPARTICLE_CONSTS = {
}

IMPORT_MODULES = ['mparticle', 'mparticle.api_client', 'mparticle.apis.events_api', 'mparticle.configuration', 'mparticle.models.api_response', 'mparticle.models.api_response_errors', 'mparticle.models.app_event', 'mparticle.models.application_information', 'mparticle.models.application_state_transition_event', 'mparticle.models.attribution_info', 'mparticle.models.batch', 'mparticle.models.batch_context', 'mparticle.models.breadcrumb_event', 'mparticle.models.ccpa_consent_state', 'mparticle.models.commerce_event', 'mparticle.models.consent_state', 'mparticle.models.crash_report_event', 'mparticle.models.data_plan_context', 'mparticle.models.device_current_state', 'mparticle.models.device_information', 'mparticle.models.event_base', 'mparticle.models.event_data', 'mparticle.models.first_run_event', 'mparticle.models.gdpr_consent_state', 'mparticle.models.geo_location', 'mparticle.models.media_info', 'mparticle.models.network_performance_event', 'mparticle.models.opt_out_event', 'mparticle.models.product', 'mparticle.models.product_action', 'mparticle.models.product_impression', 'mparticle.models.profile_event', 'mparticle.models.promotion', 'mparticle.models.promotion_action', 'mparticle.models.push_message_event', 'mparticle.models.push_registration_event', 'mparticle.models.screen_view_event', 'mparticle.models.session_end_event', 'mparticle.models.session_start_event', 'mparticle.models.shopping_cart', 'mparticle.models.source_information', 'mparticle.models.user_attribute_change_event', 'mparticle.models.user_identities', 'mparticle.rest']
IMPORT_CHECK = r"(?<![\w.])(?:mparticle)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MPARTICLE_HELP = [
    "# mparticle - مكتبة mparticle للغة APL",
]

_MPARTICLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mparticle_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MPARTICLE_CONSTS:
        return MPARTICLE_CONSTS[word]
    if word in MPARTICLE_FUNCS:
        return MPARTICLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MPARTICLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MPARTICLE_TOKEN.sub(_mparticle_replace, text)
