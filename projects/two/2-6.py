import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler


class QualityCultureEvaluator:
    """质量文化评估系统"""

    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.scaler = StandardScaler()
        self.is_trained = False

    def comprehensive_evaluation(self, team_data):
        """综合评估"""
        technical_score = self.__assess_technical_maturity(team_data)
        process_score = self.__evaluate_process_discipline(team_data)
        human_score = self.__assess_human_factors(team_data)

        overall_score = (technical_score * 0.4 + process_score * 0.3 + human_score * 0.3) * 100

        culture_level = self.__classify_culture_level(overall_score)
        recommendations = self.__generate_recommendations(technical_score, process_score, human_score)

        return {
            'overall_score': round(overall_score, 1),
            'culture_level': culture_level,
            'technical_maturity': round(technical_score * 100, 1),
            'process_discipline': round(process_score * 100, 1),
            'human_factors': round(human_score * 100, 1),
            'key_strengths': self.__identify_strengths(technical_score, process_score, human_score),
            'improvement_areas': self.__identify_improvement_areas(technical_score, process_score, human_score),
            'recommendations': recommendations
        }

    def __assess_technical_maturity(self, data):
        """评估技术成熟度"""
        scores = []

        # 工具使用成熟度
        if data.get('has_ci_cd', False):
            scores.append(0.8)
        if data.get('has_automated_testing', False):
            scores.append(0.9)
        if data.get('test_coverage', 0) > 80:
            scores.append(0.7)
        elif data.get('test_coverage', 0) > 60:
            scores.append(0.5)
        else:
            scores.append(0.2)

        if data.get('code_review_rate', 0) > 90:
            scores.append(0.9)
        elif data.get('code_review_rate', 0) > 70:
            scores.append(0.7)
        else:
            scores.append(0.3)

        if data.get('static_analysis_tools', 0) >= 2:
            scores.append(0.8)
        elif data.get('static_analysis_tools', 0) >= 1:
            scores.append(0.5)
        else:
            scores.append(0.2)

        return sum(scores) / len(scores) if scores else 0

    def __evaluate_process_discipline(self, data):
        """评估流程纪律"""
        scores = []

        # 流程遵循度
        if data.get('definition_of_done_followed', True):
            scores.append(0.8)
        else:
            scores.append(0.3)

        if data.get('bug_triage_regularity', 0) > 0.8:
            scores.append(0.7)
        else:
            scores.append(0.4)

        if data.get('retrospective_effectiveness', 0) > 0.7:
            scores.append(0.9)
        elif data.get('retrospective_effectiveness', 0) > 0.5:
            scores.append(0.6)
        else:
            scores.append(0.3)

        if data.get('quality_metrics_tracking', True):
            scores.append(0.8)
        else:
            scores.append(0.3)

        return sum(scores) / len(scores) if scores else 0

    def __assess_human_factors(self, data):
        """评估人文因素"""
        scores = []

        # 团队文化
        if data.get('psychological_safety', 0) > 0.7:
            scores.append(0.9)
        elif data.get('psychological_safety', 0) > 0.5:
            scores.append(0.6)
        else:
            scores.append(0.3)

        if data.get('knowledge_sharing', 0) > 0.8:
            scores.append(0.8)
        elif data.get('knowledge_sharing', 0) > 0.6:
            scores.append(0.5)
        else:
            scores.append(0.3)

        if data.get('quality_ownership', 0) > 0.8:
            scores.append(0.9)
        elif data.get('quality_ownership', 0) > 0.6:
            scores.append(0.7)
        else:
            scores.append(0.4)

        if data.get('continuous_learning', 0) > 0.7:
            scores.append(0.8)
        elif data.get('continuous_learning', 0) > 0.5:
            scores.append(0.6)
        else:
            scores.append(0.3)

        return sum(scores) / len(scores) if scores else 0

    def __classify_culture_level(self, score):
        """分类文化等级"""
        if score >= 85:
            return "卓越"
        elif score >= 70:
            return "成熟"
        elif score >= 55:
            return "发展中"
        elif score >= 40:
            return "起步"
        else:
            return "需要改进"

    def __identify_strengths(self, tech_score, process_score, human_score):
        """识别优势"""
        strengths = []
        if tech_score > 0.7:
            strengths.append("技术工具成熟")
        if process_score > 0.7:
            strengths.append("流程纪律良好")
        if human_score > 0.7:
            strengths.append("团队文化健康")
        return strengths if strengths else ["有改进潜力"]

    def __identify_improvement_areas(self, tech_score, process_score, human_score):
        """识别改进领域"""
        areas = []
        if tech_score < 0.5:
            areas.append("技术工具建设")
        if process_score < 0.5:
            areas.append("流程规范化")
        if human_score < 0.5:
            areas.append("团队文化建设")
        return areas

    def __generate_recommendations(self, tech_score, process_score, human_score):
        """生成改进建议"""
        recommendations = []

        if tech_score < 0.6:
            recommendations.append("引入持续集成和自动化测试工具")
            recommendations.append("提高代码审查覆盖率")

        if process_score < 0.6:
            recommendations.append("建立明确的质量门禁")
            recommendations.append("定期进行缺陷根因分析")

        if human_score < 0.6:
            recommendations.append("建立心理安全环境，鼓励问题上报")
            recommendations.append("组织技术分享和质量意识培训")

        if len(recommendations) == 0:
            recommendations.append("继续保持当前良好实践，关注持续改进")

        return recommendations


def generate_sample_teams():
    """生成示例团队数据"""
    teams = [
        {
            'name': '精英团队',
            'has_ci_cd': True,
            'has_automated_testing': True,
            'test_coverage': 85,
            'code_review_rate': 95,
            'static_analysis_tools': 3,
            'definition_of_done_followed': True,
            'bug_triage_regularity': 0.9,
            'retrospective_effectiveness': 0.8,
            'quality_metrics_tracking': True,
            'psychological_safety': 0.8,
            'knowledge_sharing': 0.9,
            'quality_ownership': 0.85,
            'continuous_learning': 0.8
        },
        {
            'name': '成长团队',
            'has_ci_cd': True,
            'has_automated_testing': False,
            'test_coverage': 65,
            'code_review_rate': 75,
            'static_analysis_tools': 1,
            'definition_of_done_followed': True,
            'bug_triage_regularity': 0.6,
            'retrospective_effectiveness': 0.5,
            'quality_metrics_tracking': True,
            'psychological_safety': 0.6,
            'knowledge_sharing': 0.7,
            'quality_ownership': 0.6,
            'continuous_learning': 0.5
        },
        {
            'name': '起步团队',
            'has_ci_cd': False,
            'has_automated_testing': False,
            'test_coverage': 30,
            'code_review_rate': 40,
            'static_analysis_tools': 0,
            'definition_of_done_followed': False,
            'bug_triage_regularity': 0.3,
            'retrospective_effectiveness': 0.2,
            'quality_metrics_tracking': False,
            'psychological_safety': 0.4,
            'knowledge_sharing': 0.3,
            'quality_ownership': 0.4,
            'continuous_learning': 0.3
        }
    ]
    return teams



if __name__ == "__main__":
    print("=== 质量文化评估系统 ===\n")

    evaluator = QualityCultureEvaluator()
    sample_teams = generate_sample_teams()

    for team in sample_teams:
        print(f"\n评估团队: {team['name']}")
        print("=" * 50)

        result = evaluator.comprehensive_evaluation(team)

        print(f"综合得分: {result['overall_score']} - {result['culture_level']}")
        print(f"技术成熟度: {result['technical_maturity']}")
        print(f"流程纪律: {result['process_discipline']}")
        print(f"人文因素: {result['human_factors']}")
        print(f"关键优势: {', '.join(result['key_strengths'])}")
        print(f"改进领域: {', '.join(result['improvement_areas'])}")
        print("改进建议:")
        for i, rec in enumerate(result['recommendations'], 1):
            print(f"  {i}. {rec}")