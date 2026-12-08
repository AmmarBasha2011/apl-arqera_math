"""مولّد تلقائياً — مكتبة arqera_math لـ APL.

مكتبة arqera_math للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية arqera_math، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARQERA_MATH_FUNCS = {
    "ارقيرا_ماث_بريكونديتيونس_بريكونديتيون_بروفيل": "arqera_math.preconditions.PreconditionProfile",
    "ارقيرا_ماث_بريكونديتيونس_بريكونديتيون_بروفيل_إلى_قاموس": "arqera_math.preconditions.PreconditionProfile.to_dict",
    "ارقيرا_ماث_بريكونديتيونس_كومبوت_دومين_بريورس": "arqera_math.preconditions.compute_domain_priors",
    "ارقيرا_ماث_بريكونديتيونس_كومبوت_ينتيتي_بريور": "arqera_math.preconditions.compute_entity_prior",
    "ارقيرا_ماث_بيسيان_بيسيان_تروست_سيرفيك": "arqera_math.bayesian.BayesianTrustService",
    "ارقيرا_ماث_بيسيان_بيسيان_تروست_سيرفيك_إنشاء_بيليف": "arqera_math.bayesian.BayesianTrustService.create_belief",
    "ارقيرا_ماث_بيسيان_بيسيان_تروست_سيرفيك_جلب_بيليف": "arqera_math.bayesian.BayesianTrustService.get_belief",
    "ارقيرا_ماث_بيسيان_بيسيان_تروست_سيرفيك_جلب_كل_بيليفس": "arqera_math.bayesian.BayesianTrustService.get_all_beliefs",
    "ارقيرا_ماث_بيسيان_بيسيان_تروست_سيرفيك_حدّث_تروست": "arqera_math.bayesian.BayesianTrustService.update_trust",
    "ارقيرا_ماث_بيسيان_بيسيان_تروست_سيرفيك_كومبوت_فيشير_ينفورماتيون": "arqera_math.bayesian.BayesianTrustService.compute_fisher_information",
    "ارقيرا_ماث_بيسيان_بيسيان_تروست_سيرفيك_كومبوت_كريديبل_ينتيرفال": "arqera_math.bayesian.BayesianTrustService.compute_credible_interval",
    "ارقيرا_ماث_بيسيان_بيسيان_تروست_سيرفيك_كومبوت_يكسبيكتيد_تروست": "arqera_math.bayesian.BayesianTrustService.compute_expected_trust",
    "ارقيرا_ماث_بيسيان_بيسيان_حدّث": "arqera_math.bayesian.bayesian_update",
    "ارقيرا_ماث_بيسيان_بيليف_حالة": "arqera_math.bayesian.BeliefState",
    "ارقيرا_ماث_بيسيان_بيليف_حالة_إلى_قاموس": "arqera_math.bayesian.BeliefState.to_dict",
    "ارقيرا_ماث_بيسيان_تروست_حدّث": "arqera_math.bayesian.TrustUpdate",
    "ارقيرا_ماث_بيسيان_تروست_حدّث_إلى_قاموس": "arqera_math.bayesian.TrustUpdate.to_dict",
    "ارقيرا_ماث_بيسيان_تروست_فروم_يفيدينك": "arqera_math.bayesian.trust_from_evidence",
    "ارقيرا_ماث_بيسيان_فيشير_ينفورماتيون": "arqera_math.bayesian.fisher_information",
    "ارقيرا_ماث_بيسيان_فيشير_ينفورماتيون_نتيجة": "arqera_math.bayesian.FisherInformationResult",
    "ارقيرا_ماث_بيسيان_فيشير_ينفورماتيون_نتيجة_إلى_قاموس": "arqera_math.bayesian.FisherInformationResult.to_dict",
    "ارقيرا_ماث_بيسيان_كرامير_راو_باوند": "arqera_math.bayesian.cramer_rao_bound",
    "ارقيرا_ماث_تيمبورال_ديناميكس_تروست_فوريكاست": "arqera_math.temporal_dynamics.TrustForecast",
    "ارقيرا_ماث_تيمبورال_ديناميكس_تروست_فوريكاست_إلى_قاموس": "arqera_math.temporal_dynamics.TrustForecast.to_dict",
    "ارقيرا_ماث_تيمبورال_ديناميكس_تريند_اناليسيس": "arqera_math.temporal_dynamics.TrendAnalysis",
    "ارقيرا_ماث_تيمبورال_ديناميكس_تريند_اناليسيس_إلى_قاموس": "arqera_math.temporal_dynamics.TrendAnalysis.to_dict",
    "ارقيرا_ماث_تيمبورال_ديناميكس_تريند_بوينت": "arqera_math.temporal_dynamics.TrendPoint",
    "ارقيرا_ماث_تيمبورال_ديناميكس_ديتيكت_انومالي": "arqera_math.temporal_dynamics.detect_anomaly",
    "ارقيرا_ماث_تيمبورال_ديناميكس_فوريكاست_تروست": "arqera_math.temporal_dynamics.forecast_trust",
    "ارقيرا_ماث_تيمبورال_ديناميكس_لينير_تريند": "arqera_math.temporal_dynamics.linear_trend",
    "ارقيرا_ماث_جام_ثيوري_إنشاء_كليم": "arqera_math.game_theory.create_claim",
    "ارقيرا_ماث_جام_ثيوري_اوكتيون_نتيجة": "arqera_math.game_theory.AuctionResult",
    "ارقيرا_ماث_جام_ثيوري_اوكتيون_نتيجة_إلى_قاموس": "arqera_math.game_theory.AuctionResult.to_dict",
    "ارقيرا_ماث_جام_ثيوري_ريساورك_اوكتيون": "arqera_math.game_theory.ResourceAuction",
    "ارقيرا_ماث_جام_ثيوري_ريساورك_اوكتيون_ريسولف_كونفليكت": "arqera_math.game_theory.ResourceAuction.resolve_conflict",
    "ارقيرا_ماث_جام_ثيوري_ريساورك_اوكتيون_كومبوت_سوسيال_ويلفار": "arqera_math.game_theory.ResourceAuction.compute_social_welfare",
    "ارقيرا_ماث_جام_ثيوري_ريساورك_اوكتيون_كومبوت_كليم_سكور": "arqera_math.game_theory.ResourceAuction.compute_claim_score",
    "ارقيرا_ماث_جام_ثيوري_ريساورك_اوكتيون_هل_باريتو_وبتيمال": "arqera_math.game_theory.ResourceAuction.is_pareto_optimal",
    "ارقيرا_ماث_جام_ثيوري_ريساورك_كليم": "arqera_math.game_theory.ResourceClaim",
    "ارقيرا_ماث_جام_ثيوري_ريساورك_كليم_إلى_قاموس": "arqera_math.game_theory.ResourceClaim.to_dict",
    "ارقيرا_ماث_جراف_اناليسيس_جد_هوبس_اند_اوثوريتيس": "arqera_math.graph_analysis.find_hubs_and_authorities",
    "ارقيرا_ماث_جراف_اناليسيس_جراف_اناليسيس_سيرفيك": "arqera_math.graph_analysis.GraphAnalysisService",
    "ارقيرا_ماث_جراف_اناليسيس_جراف_اناليسيس_سيرفيك_اناليز_جراف": "arqera_math.graph_analysis.GraphAnalysisService.analyze_graph",
    "ارقيرا_ماث_جراف_اناليسيس_جراف_اناليسيس_سيرفيك_جد_كريتيكال_نوديس": "arqera_math.graph_analysis.GraphAnalysisService.find_critical_nodes",
    "ارقيرا_ماث_جراف_اناليسيس_جراف_اناليسيس_سيرفيك_جلب_نود_يمبورتانك": "arqera_math.graph_analysis.GraphAnalysisService.get_node_importance",
    "ارقيرا_ماث_جراف_اناليسيس_جراف_اناليسيس_سيرفيك_كومبوت_باجيرانك": "arqera_math.graph_analysis.GraphAnalysisService.compute_pagerank",
    "ارقيرا_ماث_جراف_اناليسيس_جراف_اناليسيس_سيرفيك_كومبوت_ديجري_سينتراليتي": "arqera_math.graph_analysis.GraphAnalysisService.compute_degree_centrality",
    "ارقيرا_ماث_جراف_اناليسيس_جراف_اناليسيس_سيرفيك_كومبوت_كلوستيرينج_كويفيسينت": "arqera_math.graph_analysis.GraphAnalysisService.compute_clustering_coefficient",
    "ارقيرا_ماث_جراف_اناليسيس_سيمبل_باجيرانك": "arqera_math.graph_analysis.simple_pagerank",
    "ارقيرا_ماث_جراف_اناليسيس_سينتراليتي_ميتريكس": "arqera_math.graph_analysis.CentralityMetrics",
    "ارقيرا_ماث_جراف_اناليسيس_سينتراليتي_ميتريكس_إلى_قاموس": "arqera_math.graph_analysis.CentralityMetrics.to_dict",
    "ارقيرا_ماث_جراف_اناليسيس_نود_يمبورتانك": "arqera_math.graph_analysis.NodeImportance",
    "ارقيرا_ماث_جراف_اناليسيس_نود_يمبورتانك_إلى_قاموس": "arqera_math.graph_analysis.NodeImportance.to_dict",
    "ارقيرا_ماث_ديسيسيون_ثيوري_ديسيسيون_خيار": "arqera_math.decision_theory.DecisionOption",
    "ارقيرا_ماث_ديسيسيون_ثيوري_ديسيسيون_رانك": "arqera_math.decision_theory.decision_rank",
    "ارقيرا_ماث_ديسيسيون_ثيوري_ديسيسيون_كريتيريون": "arqera_math.decision_theory.DecisionCriterion",
    "ارقيرا_ماث_ديسيسيون_ثيوري_ديسيسيون_ماتريكس": "arqera_math.decision_theory.DecisionMatrix",
    "ارقيرا_ماث_ديسيسيون_ثيوري_ديسيسيون_ماتريكس_سينسيتيفيتي_اناليسيس": "arqera_math.decision_theory.DecisionMatrix.sensitivity_analysis",
    "ارقيرا_ماث_ديسيسيون_ثيوري_ديسيسيون_ماتريكس_يفالوات": "arqera_math.decision_theory.DecisionMatrix.evaluate",
    "ارقيرا_ماث_ديسيسيون_ثيوري_ديسيسيون_نتيجة": "arqera_math.decision_theory.DecisionResult",
    "ارقيرا_ماث_ديسيسيون_ثيوري_ديسيسيون_نتيجة_إلى_قاموس": "arqera_math.decision_theory.DecisionResult.to_dict",
    "ارقيرا_ماث_ديسيسيون_ثيوري_ويغتيد_سكور": "arqera_math.decision_theory.weighted_score",
    "ارقيرا_ماث_ستابيليتي_تشيك_ستابيليتي": "arqera_math.stability.check_stability",
    "ارقيرا_ماث_ستابيليتي_ستابيليتي_اناليسيس": "arqera_math.stability.StabilityAnalysis",
    "ارقيرا_ماث_ستابيليتي_ستابيليتي_اناليسيس_إلى_قاموس": "arqera_math.stability.StabilityAnalysis.to_dict",
    "ارقيرا_ماث_ستابيليتي_ستابيليتي_سيرفيك": "arqera_math.stability.StabilityService",
    "ارقيرا_ماث_ستابيليتي_ستابيليتي_سيرفيك_تشيك_ستابيليتي": "arqera_math.stability.StabilityService.check_stability",
    "ارقيرا_ماث_ستابيليتي_ستابيليتي_سيرفيك_ليابونوف_فونكتيون": "arqera_math.stability.StabilityService.lyapunov_function",
    "ارقيرا_ماث_ستابيليتي_ليابونوف_فونكتيون": "arqera_math.stability.lyapunov_function",
    "ارقيرا_ماث_ستيجميرجي_حدّث_فيرومون": "arqera_math.stigmergy.update_pheromone",
    "ارقيرا_ماث_ستيجميرجي_ستيجميرجي_سيرفيك": "arqera_math.stigmergy.StigmergyService",
    "ارقيرا_ماث_ستيجميرجي_ستيجميرجي_سيرفيك_جلب_تريل": "arqera_math.stigmergy.StigmergyService.get_trail",
    "ارقيرا_ماث_ستيجميرجي_ستيجميرجي_سيرفيك_جلب_فيرومون_جرادينت": "arqera_math.stigmergy.StigmergyService.get_pheromone_gradient",
    "ارقيرا_ماث_ستيجميرجي_ستيجميرجي_سيرفيك_جلب_ميتريكس": "arqera_math.stigmergy.StigmergyService.get_metrics",
    "ارقيرا_ماث_ستيجميرجي_ستيجميرجي_سيرفيك_ديبوسيت_فيرومون": "arqera_math.stigmergy.StigmergyService.deposit_pheromone",
    "ارقيرا_ماث_ستيجميرجي_ستيجميرجي_سيرفيك_يفابورات": "arqera_math.stigmergy.StigmergyService.evaporate",
    "ارقيرا_ماث_ستيجميرجي_ستيجميرجي_ميتريكس": "arqera_math.stigmergy.StigmergyMetrics",
    "ارقيرا_ماث_ستيجميرجي_ستيجميرجي_ميتريكس_إلى_قاموس": "arqera_math.stigmergy.StigmergyMetrics.to_dict",
    "ارقيرا_ماث_ستيجميرجي_فيرومون_تريل": "arqera_math.stigmergy.PheromoneTrail",
    "ارقيرا_ماث_ستيجميرجي_فيرومون_تريل_إلى_قاموس": "arqera_math.stigmergy.PheromoneTrail.to_dict",
    "ارقيرا_ماث_ستيجميرجي_فيرومون_جرادينت": "arqera_math.stigmergy.pheromone_gradient",
    "ارقيرا_ماث_كوروم_سينسينج_كوروم_ريسبونس": "arqera_math.quorum_sensing.QuorumResponse",
    "ارقيرا_ماث_كوروم_سينسينج_كوروم_ريسبونس_إلى_قاموس": "arqera_math.quorum_sensing.QuorumResponse.to_dict",
    "ارقيرا_ماث_كوروم_سينسينج_كوروم_سينسينج_سيرفيك": "arqera_math.quorum_sensing.QuorumSensingService",
    "ارقيرا_ماث_كوروم_سينسينج_كوروم_سينسينج_سيرفيك_باتش_يفالوات": "arqera_math.quorum_sensing.QuorumSensingService.batch_evaluate",
    "ارقيرا_ماث_كوروم_سينسينج_كوروم_سينسينج_سيرفيك_يفالوات_سيجنال": "arqera_math.quorum_sensing.QuorumSensingService.evaluate_signal",
    "ارقيرا_ماث_كوروم_سينسينج_هيل_فونكتيون": "arqera_math.quorum_sensing.hill_function",
    "ارقيرا_ماث_كونترول_ثيوري_PID_كونترولير": "arqera_math.control_theory.PIDController",
    "ارقيرا_ماث_كونترول_ثيوري_PID_كونترولير_جلب_حالة": "arqera_math.control_theory.PIDController.get_state",
    "ارقيرا_ماث_كونترول_ثيوري_PID_كونترولير_ريسيت": "arqera_math.control_theory.PIDController.reset",
    "ارقيرا_ماث_كونترول_ثيوري_PID_كونترولير_كومبوت": "arqera_math.control_theory.PIDController.compute",
    "ارقيرا_ماث_كونترول_ثيوري_سيمبل_بيد_ستيب": "arqera_math.control_theory.simple_pid_step",
    "ارقيرا_ماث_كونترول_ثيوري_كونترول_اكتيون": "arqera_math.control_theory.ControlAction",
    "ارقيرا_ماث_كونترول_ثيوري_كونترول_اكتيون_إلى_قاموس": "arqera_math.control_theory.ControlAction.to_dict",
    "ارقيرا_ماث_كونترول_ثيوري_كونترولير_حالة": "arqera_math.control_theory.ControllerState",
    "ارقيرا_ماث_كونترول_ثيوري_كونترولير_حالة_إلى_قاموس": "arqera_math.control_theory.ControllerState.to_dict",
    "ارقيرا_ماث_كونستانتس_جلب_كونستانت": "arqera_math.constants.get_constant",
    "ارقيرا_ماث_كونستانتس_جلب_كونستانت_معلومات": "arqera_math.constants.get_constant_info",
    "ارقيرا_ماث_كونستانتس_فاليدات_كونستانت_حدّث": "arqera_math.constants.validate_constant_update",
    "ارقيرا_ماث_كونستانتس_قائمة_كونستانتس_حسب_دومين": "arqera_math.constants.list_constants_by_domain",
    "ارقيرا_ماث_كونستانتس_كونستانت_دومين": "arqera_math.constants.ConstantDomain",
    "ارقيرا_ماث_كونستانتس_ماث_كونستانت": "arqera_math.constants.MathConstant",
    "ارقيرا_ماث_كونستانتس_ماث_كونستانت_إلى_قاموس": "arqera_math.constants.MathConstant.to_dict",
    "ارقيرا_ماث_كونستانتس_ماث_كونستانت_فاليدات": "arqera_math.constants.MathConstant.validate",
    "ارقيرا_ماث_كويوينج_اجينت_كويوي": "arqera_math.queueing.AgentQueue",
    "ارقيرا_ماث_كويوينج_اجينت_كويوي_إلى_قاموس": "arqera_math.queueing.AgentQueue.to_dict",
    "ارقيرا_ماث_كويوينج_كويوي_ميتريكس": "arqera_math.queueing.QueueMetrics",
    "ارقيرا_ماث_كويوينج_كويوي_ميتريكس_إلى_قاموس": "arqera_math.queueing.QueueMetrics.to_dict",
    "ارقيرا_ماث_كويوينج_كويوينج_سيرفيك": "arqera_math.queueing.QueueingService",
    "ارقيرا_ماث_كويوينج_كويوينج_سيرفيك_ريكويريد_سيرفيرس_فور_تارجيت_انتظار": "arqera_math.queueing.QueueingService.required_servers_for_target_wait",
    "ارقيرا_ماث_كويوينج_كويوينج_سيرفيك_كالكولات_م_1_ميتريكس": "arqera_math.queueing.QueueingService.calculate_mm1_metrics",
    "ارقيرا_ماث_كويوينج_كويوينج_سيرفيك_كالكولات_مك_ميتريكس": "arqera_math.queueing.QueueingService.calculate_mmc_metrics",
    "ارقيرا_ماث_كويوينج_كويوينج_سيرفيك_يستيمات_انتظار_وقت": "arqera_math.queueing.QueueingService.estimate_wait_time",
    "ارقيرا_ماث_مولتي_وبجيكتيف_باريتو_بوينت": "arqera_math.multi_objective.ParetoPoint",
    "ارقيرا_ماث_مولتي_وبجيكتيف_باريتو_بوينت_إلى_قاموس": "arqera_math.multi_objective.ParetoPoint.to_dict",
    "ارقيرا_ماث_مولتي_وبجيكتيف_باريتو_فرونتير": "arqera_math.multi_objective.pareto_frontier",
    "ارقيرا_ماث_مولتي_وبجيكتيف_باريتو_نتيجة": "arqera_math.multi_objective.ParetoResult",
    "ارقيرا_ماث_مولتي_وبجيكتيف_باريتو_نتيجة_إلى_قاموس": "arqera_math.multi_objective.ParetoResult.to_dict",
    "ارقيرا_ماث_مولتي_وبجيكتيف_دوميناتيس": "arqera_math.multi_objective.dominates",
    "ارقيرا_ماث_مولتي_وبجيكتيف_وبجيكتيف_ويغت": "arqera_math.multi_objective.ObjectiveWeight",
    "ارقيرا_ماث_مولتي_وبجيكتيف_ويغتيد_مجموع": "arqera_math.multi_objective.weighted_sum",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_KL_ديفيرجينك_نتيجة": "arqera_math.information_theory.KLDivergenceResult",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_KL_ديفيرجينك_نتيجة_إلى_قاموس": "arqera_math.information_theory.KLDivergenceResult.to_dict",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_بيتا_كل_ديفيرجينك": "arqera_math.information_theory.beta_kl_divergence",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_بيناري_ينتروبي": "arqera_math.information_theory.binary_entropy",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_ريني_ينتروبي": "arqera_math.information_theory.renyi_entropy",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_ريني_ينتروبي_نتيجة": "arqera_math.information_theory.RenyiEntropyResult",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_ريني_ينتروبي_نتيجة_إلى_قاموس": "arqera_math.information_theory.RenyiEntropyResult.to_dict",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_كل_ديفيرجينك": "arqera_math.information_theory.kl_divergence",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_نود_ينتروبي": "arqera_math.information_theory.NodeEntropy",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_نود_ينتروبي_إلى_قاموس": "arqera_math.information_theory.NodeEntropy.to_dict",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_ينتروبي": "arqera_math.information_theory.entropy",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_ينتروبي_ميتريكس": "arqera_math.information_theory.EntropyMetrics",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_ينتروبي_ميتريكس_إلى_قاموس": "arqera_math.information_theory.EntropyMetrics.to_dict",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_ينفورماتيون_ثيوري_سيرفيك": "arqera_math.information_theory.InformationTheoryService",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_ينفورماتيون_ثيوري_سيرفيك_اناليز_جراف_ينتروبي": "arqera_math.information_theory.InformationTheoryService.analyze_graph_entropy",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_ينفورماتيون_ثيوري_سيرفيك_سوجيست_برونينج": "arqera_math.information_theory.InformationTheoryService.suggest_pruning",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_ينفورماتيون_ثيوري_سيرفيك_كالكولات_ريني_ينتروبي": "arqera_math.information_theory.InformationTheoryService.calculate_renyi_entropy",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_ينفورماتيون_ثيوري_سيرفيك_كالكولات_شانون_ينتروبي": "arqera_math.information_theory.InformationTheoryService.calculate_shannon_entropy",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_ينفورماتيون_ثيوري_سيرفيك_كالكولات_كل_ديفيرجينك": "arqera_math.information_theory.InformationTheoryService.calculate_kl_divergence",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_ينفورماتيون_ثيوري_سيرفيك_كالكولات_موتوال_ينفورماتيون": "arqera_math.information_theory.InformationTheoryService.calculate_mutual_information",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_ينفورماتيون_ثيوري_سيرفيك_كالكولات_نود_ينتروبي": "arqera_math.information_theory.InformationTheoryService.calculate_node_entropy",
    "ارقيرا_ماث_ينفورماتيون_ثيوري_ينفورماتيون_ثيوري_سيرفيك_كالكولات_ينفورماتيون_جين": "arqera_math.information_theory.InformationTheoryService.calculate_information_gain",
}

ARQERA_MATH_CONSTS = {
    "ارقيرا_ماث_جام_ثيوري_ريساورك_اوكتيون_ريبوتاتيون_ويغت": "arqera_math.game_theory.ResourceAuction.REPUTATION_WEIGHT",
    "ارقيرا_ماث_جام_ثيوري_ريساورك_اوكتيون_ورجينسي_ويغت": "arqera_math.game_theory.ResourceAuction.URGENCY_WEIGHT",
    "ارقيرا_ماث_جام_ثيوري_ريساورك_اوكتيون_يمبورتانك_ويغت": "arqera_math.game_theory.ResourceAuction.IMPORTANCE_WEIGHT",
    "ارقيرا_ماث_كونستانتس_كونستانت_دومين_GRAPH": "arqera_math.constants.ConstantDomain.GRAPH",
    "ارقيرا_ماث_كونستانتس_كونستانت_دومين_SMALL_WORLD": "arqera_math.constants.ConstantDomain.SMALL_WORLD",
    "ارقيرا_ماث_كونستانتس_كونستانت_دومين_TRUST": "arqera_math.constants.ConstantDomain.TRUST",
    "ارقيرا_ماث_كونستانتس_كونستانت_دومين_بيسيان": "arqera_math.constants.ConstantDomain.BAYESIAN",
    "ارقيرا_ماث_كونستانتس_كونستانت_دومين_ستابيليتي": "arqera_math.constants.ConstantDomain.STABILITY",
    "ارقيرا_ماث_كونستانتس_كونستانت_دومين_ستيجميرجي": "arqera_math.constants.ConstantDomain.STIGMERGY",
    "ارقيرا_ماث_كونستانتس_كونستانت_دومين_كوفيراج": "arqera_math.constants.ConstantDomain.COVERAGE",
    "ارقيرا_ماث_كونستانتس_كونستانت_دومين_كونترول": "arqera_math.constants.ConstantDomain.CONTROL",
    "ارقيرا_ماث_كونستانتس_كونستانت_دومين_كوندوكتانك": "arqera_math.constants.ConstantDomain.CONDUCTANCE",
    "ارقيرا_ماث_كونستانتس_كونستانت_دومين_كويوينج": "arqera_math.constants.ConstantDomain.QUEUEING",
    "ارقيرا_ماث_كونستانتس_كونستانت_دومين_يكونوميكس": "arqera_math.constants.ConstantDomain.ECONOMICS",
    "ارقيرا_ماث_كونستانتس_كونستانت_دومين_ينتروبي": "arqera_math.constants.ConstantDomain.ENTROPY",
}

IMPORT_MODULES = ['arqera_math', 'arqera_math.bayesian', 'arqera_math.constants', 'arqera_math.control_theory', 'arqera_math.decision_theory', 'arqera_math.game_theory', 'arqera_math.graph_analysis', 'arqera_math.information_theory', 'arqera_math.multi_objective', 'arqera_math.preconditions', 'arqera_math.queueing', 'arqera_math.quorum_sensing', 'arqera_math.stability', 'arqera_math.stigmergy', 'arqera_math.temporal_dynamics']
IMPORT_CHECK = r"(?<![\w.])(?:arqera_math)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARQERA_MATH_HELP = [
    "# arqera_math - مكتبة arqera_math للغة APL",
]

_ARQERA_MATH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _arqera_math_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARQERA_MATH_CONSTS:
        return ARQERA_MATH_CONSTS[word]
    if word in ARQERA_MATH_FUNCS:
        return ARQERA_MATH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARQERA_MATH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARQERA_MATH_TOKEN.sub(_arqera_math_replace, text)
