"""مولّد تلقائياً — مكتبة codeeval_adjudication_engine لـ APL.

مكتبة codeeval_adjudication_engine للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية codeeval_adjudication_engine، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CODEEVAL_ADJUDICATION_ENGINE_FUNCS = {
    "كوديفال_ادجوديكاتيون_ينجين_اوديتينج_داتاباس_اوديت_لوجير": "codeeval_adjudication_engine.auditing.DatabaseAuditLogger",
    "كوديفال_ادجوديكاتيون_ينجين_اوديتينج_داتاباس_اوديت_لوجير_سجل_تجس_فيناليزاتيون": "codeeval_adjudication_engine.auditing.DatabaseAuditLogger.log_tgs_finalization",
    "كوديفال_ادجوديكاتيون_ينجين_اوديتينج_داتاباس_اوديت_لوجير_سجل_فوت_اكتيون": "codeeval_adjudication_engine.auditing.DatabaseAuditLogger.log_vote_action",
    "كوديفال_ادجوديكاتيون_ينجين_اوديتينج_داتاباس_اوديت_لوجير_سجل_وفيريد_اكتيون": "codeeval_adjudication_engine.auditing.DatabaseAuditLogger.log_override_action",
    "كوديفال_ادجوديكاتيون_ينجين_بريسينتير_بيانات_بريسينتير": "codeeval_adjudication_engine.presenter.DataPresenter",
    "كوديفال_ادجوديكاتيون_ينجين_بريسينتير_بيانات_بريسينتير_جلب_كونسيبتس_فور_ريفيو": "codeeval_adjudication_engine.presenter.DataPresenter.get_concepts_for_review",
    "كوديفال_ادجوديكاتيون_ينجين_تجس_فاكتوري_TGS_فاكتوري": "codeeval_adjudication_engine.tgs_factory.TGSFactory",
    "كوديفال_ادجوديكاتيون_ينجين_تجس_فاكتوري_TGS_فاكتوري_تشيك_اند_فيناليز": "codeeval_adjudication_engine.tgs_factory.TGSFactory.check_and_finalize",
    "كوديفال_ادجوديكاتيون_ينجين_تراكير_بروجريس_تراكير": "codeeval_adjudication_engine.tracker.ProgressTracker",
    "كوديفال_ادجوديكاتيون_ينجين_تراكير_بروجريس_تراكير_جلب_اجريجاتيد_داشبورد_ميتريكس": "codeeval_adjudication_engine.tracker.ProgressTracker.get_aggregated_dashboard_metrics",
    "كوديفال_ادجوديكاتيون_ينجين_تراكير_بروجريس_تراكير_جلب_ينديفيدوال_بروجريس": "codeeval_adjudication_engine.tracker.ProgressTracker.get_individual_progress",
    "كوديفال_ادجوديكاتيون_ينجين_ريكوردير_فوت_ريكوردير": "codeeval_adjudication_engine.recorder.VoteRecorder",
    "كوديفال_ادجوديكاتيون_ينجين_ريكوردير_فوت_ريكوردير_سوبميت_فوت": "codeeval_adjudication_engine.recorder.VoteRecorder.submit_vote",
    "كوديفال_ادجوديكاتيون_ينجين_كونسينسوس_كونسينسوس_كالكولاتور": "codeeval_adjudication_engine.consensus.ConsensusCalculator",
    "كوديفال_ادجوديكاتيون_ينجين_كونسينسوس_كونسينسوس_كالكولاتور_كالكولات_كونسينسوس": "codeeval_adjudication_engine.consensus.ConsensusCalculator.calculate_consensus",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_TGS_ديفينيتيون": "codeeval_adjudication_engine.models.TGS_Definition",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_TGS_فيناليزاتيون_اوديت_سجل": "codeeval_adjudication_engine.models.TGSFinalizationAuditLog",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_اجريجاتيد_بروجريس": "codeeval_adjudication_engine.models.AggregatedProgress",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_ادجوديكاتور_روستير": "codeeval_adjudication_engine.models.AdjudicatorRoster",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_ادجوديكاتيون_بيانات_باكاج": "codeeval_adjudication_engine.models.AdjudicationDataPackage",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_ادجوديكاتيون_خطأ": "codeeval_adjudication_engine.models.AdjudicationError",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_ادجوديكاتيون_فوت": "codeeval_adjudication_engine.models.AdjudicationVote",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_اوثوريزاتيون_خطأ": "codeeval_adjudication_engine.models.AuthorizationError",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_بلينديد_كونسيبت_عرض": "codeeval_adjudication_engine.models.BlindedConceptView",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_فوت_اوديت_سجل": "codeeval_adjudication_engine.models.VoteAuditLog",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_فوت_ديسيسيون": "codeeval_adjudication_engine.models.VoteDecision",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_كلينيكال_يدي": "codeeval_adjudication_engine.models.ClinicalIdea",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_كلينيكال_يدي_ستاتوس": "codeeval_adjudication_engine.models.ClinicalIdeaStatus",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_كونسيبت": "codeeval_adjudication_engine.models.Concept",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_كونسيبت_ستاتوس": "codeeval_adjudication_engine.models.ConceptStatus",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_كونسيبت_كونسينسوس_ستاتوس": "codeeval_adjudication_engine.models.ConceptConsensusStatus",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_كونكورينسي_كونفليكت_خطأ": "codeeval_adjudication_engine.models.ConcurrencyConflictError",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_وسير_كونتيكست": "codeeval_adjudication_engine.models.UserContext",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_وفيريد_اوديت_سجل": "codeeval_adjudication_engine.models.OverrideAuditLog",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_ينديفيدوال_بروجريس": "codeeval_adjudication_engine.models.IndividualProgress",
    "كوديفال_ادجوديكاتيون_ينجين_موديلس_ينفاليد_حالة_خطأ": "codeeval_adjudication_engine.models.InvalidStateError",
    "كوديفال_ادجوديكاتيون_ينجين_نوتيفيرس_تسجيل_TGS_فيناليزاتيون_نوتيفير": "codeeval_adjudication_engine.notifiers.LoggingTGSFinalizationNotifier",
    "كوديفال_ادجوديكاتيون_ينجين_نوتيفيرس_تسجيل_TGS_فيناليزاتيون_نوتيفير_نوتيفي_تجس_ريدي": "codeeval_adjudication_engine.notifiers.LoggingTGSFinalizationNotifier.notify_tgs_ready",
    "كوديفال_ادجوديكاتيون_ينجين_وركفلو_ماناجير_وركفلو_ماناجير": "codeeval_adjudication_engine.workflow_manager.WorkflowManager",
    "كوديفال_ادجوديكاتيون_ينجين_وركفلو_ماناجير_وركفلو_ماناجير_بدء_ادجوديكاتيون": "codeeval_adjudication_engine.workflow_manager.WorkflowManager.start_adjudication",
    "كوديفال_ادجوديكاتيون_ينجين_وركفلو_ماناجير_وركفلو_ماناجير_جلب_روستير": "codeeval_adjudication_engine.workflow_manager.WorkflowManager.get_roster",
    "كوديفال_ادجوديكاتيون_ينجين_وركفلو_ماناجير_وركفلو_ماناجير_حدّث_كلينيكال_يدي_ستاتوس": "codeeval_adjudication_engine.workflow_manager.WorkflowManager.update_clinical_idea_status",
    "كوديفال_ادجوديكاتيون_ينجين_وركفلو_ماناجير_وركفلو_ماناجير_حدّث_كونسيبت_ستاتوس": "codeeval_adjudication_engine.workflow_manager.WorkflowManager.update_concept_status",
    "كوديفال_ادجوديكاتيون_ينجين_وركفلو_ماناجير_وركفلو_ماناجير_موديفي_روستير": "codeeval_adjudication_engine.workflow_manager.WorkflowManager.modify_roster",
    "كوديفال_ادجوديكاتيون_ينجين_وركفلو_ماناجير_وركفلو_ماناجير_هل_ادجوديكاتور_اوثوريزيد": "codeeval_adjudication_engine.workflow_manager.WorkflowManager.is_adjudicator_authorized",
    "كوديفال_ادجوديكاتيون_ينجين_وفيريديس_وفيريد_ماناجير": "codeeval_adjudication_engine.overrides.OverrideManager",
    "كوديفال_ادجوديكاتيون_ينجين_وفيريديس_وفيريد_ماناجير_موديفي_ادجوديكاتور_روستير": "codeeval_adjudication_engine.overrides.OverrideManager.modify_adjudicator_roster",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_TGS_فيناليزاتيون_نوتيفير": "codeeval_adjudication_engine.interfaces.TGSFinalizationNotifier",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_TGS_فيناليزاتيون_نوتيفير_نوتيفي_تجس_ريدي": "codeeval_adjudication_engine.interfaces.TGSFinalizationNotifier.notify_tgs_ready",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_اوديت_لوجير": "codeeval_adjudication_engine.interfaces.AuditLogger",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_اوديت_لوجير_سجل_تجس_فيناليزاتيون": "codeeval_adjudication_engine.interfaces.AuditLogger.log_tgs_finalization",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_اوديت_لوجير_سجل_فوت_اكتيون": "codeeval_adjudication_engine.interfaces.AuditLogger.log_vote_action",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_اوديت_لوجير_سجل_وفيريد_اكتيون": "codeeval_adjudication_engine.interfaces.AuditLogger.log_override_action",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير": "codeeval_adjudication_engine.interfaces.DataAccessLayer",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_إنشاء_تجس_فيناليزاتيون_اوديت_سجل": "codeeval_adjudication_engine.interfaces.DataAccessLayer.create_tgs_finalization_audit_log",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_إنشاء_فوت": "codeeval_adjudication_engine.interfaces.DataAccessLayer.create_vote",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_إنشاء_فوت_اوديت_سجل": "codeeval_adjudication_engine.interfaces.DataAccessLayer.create_vote_audit_log",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_إنشاء_وفيريد_اوديت_سجل": "codeeval_adjudication_engine.interfaces.DataAccessLayer.create_override_audit_log",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_ترانساكتيون": "codeeval_adjudication_engine.interfaces.DataAccessLayer.transaction",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_جلب_اكتيف_روستير": "codeeval_adjudication_engine.interfaces.DataAccessLayer.get_active_roster",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_جلب_تقاطع_كونسيبتس": "codeeval_adjudication_engine.interfaces.DataAccessLayer.get_intersection_concepts",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_جلب_فوت_حسب_وسير_اند_كونسيبت": "codeeval_adjudication_engine.interfaces.DataAccessLayer.get_vote_by_user_and_concept",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_جلب_فوتيس_حسب_وسير": "codeeval_adjudication_engine.interfaces.DataAccessLayer.get_votes_by_user",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_جلب_كل_فوتيس": "codeeval_adjudication_engine.interfaces.DataAccessLayer.get_all_votes",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_جلب_كل_كونسيبت_ستاتوسيس": "codeeval_adjudication_engine.interfaces.DataAccessLayer.get_all_concept_statuses",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_جلب_كل_كونسيبت_ستاتوسيس_فور_حدّث": "codeeval_adjudication_engine.interfaces.DataAccessLayer.get_all_concept_statuses_for_update",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_جلب_كل_كونسيبتس_فور_يدي": "codeeval_adjudication_engine.interfaces.DataAccessLayer.get_all_concepts_for_idea",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_جلب_كلينيكال_يدي_ديسكريبتيون": "codeeval_adjudication_engine.interfaces.DataAccessLayer.get_clinical_idea_description",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_جلب_كلينيكال_يدي_ستاتوس": "codeeval_adjudication_engine.interfaces.DataAccessLayer.get_clinical_idea_status",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_جلب_كونسيبت_ستاتوس_فور_حدّث": "codeeval_adjudication_engine.interfaces.DataAccessLayer.get_concept_status_for_update",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_حدّث_فوت": "codeeval_adjudication_engine.interfaces.DataAccessLayer.update_vote",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_حدّث_كلينيكال_يدي_ستاتوس": "codeeval_adjudication_engine.interfaces.DataAccessLayer.update_clinical_idea_status",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_حدّث_كونسيبت_ستاتوس": "codeeval_adjudication_engine.interfaces.DataAccessLayer.update_concept_status",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_ساف_تجس": "codeeval_adjudication_engine.interfaces.DataAccessLayer.save_tgs",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_موديفي_روستير_ستاتوس": "codeeval_adjudication_engine.interfaces.DataAccessLayer.modify_roster_status",
    "كوديفال_ادجوديكاتيون_ينجين_ينتيرفاسيس_بيانات_اكسيس_لير_ينفاليدات_فوتيس": "codeeval_adjudication_engine.interfaces.DataAccessLayer.invalidate_votes",
}

CODEEVAL_ADJUDICATION_ENGINE_CONSTS = {
}

IMPORT_MODULES = ['codeeval_adjudication_engine', 'codeeval_adjudication_engine.auditing', 'codeeval_adjudication_engine.consensus', 'codeeval_adjudication_engine.interfaces', 'codeeval_adjudication_engine.models', 'codeeval_adjudication_engine.notifiers', 'codeeval_adjudication_engine.overrides', 'codeeval_adjudication_engine.presenter', 'codeeval_adjudication_engine.recorder', 'codeeval_adjudication_engine.tgs_factory', 'codeeval_adjudication_engine.tracker', 'codeeval_adjudication_engine.workflow_manager']
IMPORT_CHECK = r"(?<![\w.])(?:codeeval_adjudication_engine)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CODEEVAL_ADJUDICATION_ENGINE_HELP = [
    "# codeeval_adjudication_engine - مكتبة codeeval_adjudication_engine للغة APL",
]

_CODEEVAL_ADJUDICATION_ENGINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _codeeval_adjudication_engine_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CODEEVAL_ADJUDICATION_ENGINE_CONSTS:
        return CODEEVAL_ADJUDICATION_ENGINE_CONSTS[word]
    if word in CODEEVAL_ADJUDICATION_ENGINE_FUNCS:
        return CODEEVAL_ADJUDICATION_ENGINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CODEEVAL_ADJUDICATION_ENGINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CODEEVAL_ADJUDICATION_ENGINE_TOKEN.sub(_codeeval_adjudication_engine_replace, text)
