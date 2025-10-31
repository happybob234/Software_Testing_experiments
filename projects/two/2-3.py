from typing import Dict, List


class QualityStandardConsensus:
    """质量标准共识构建器"""

    def build_team_consensus(self, team_context: Dict) -> Dict:
        """构建团队共识"""
        core_principles = self.__define_core_principles()
        flexible_guidelines = self.__create_flexible_guidelines(team_context)

        return {
            'absolute_standards': {
                'security_zero_tolerance': '安全漏洞必须零容忍，这是不可妥协的底线',
                'basic_functionality': '核心功能必须正确实现，这是软件存在的意义',
                'data_integrity': '数据一致性和完整性必须绝对保证',
                'accessibility': '基础的可访问性标准必须满足'
            },
            'relative_standards': {
                'performance_targets': '性能指标应根据业务场景动态调整',
                'code_complexity': '复杂度阈值因团队能力和项目阶段而异',
                'test_coverage': '覆盖率目标随项目criticality等级变化',
                'ui_perfection': '用户体验的完美程度依赖资源投入和项目定位'
            },
            'consensus_mechanism': {
                'principle_based': '以核心原则为决策基础',
                'context_aware': '充分考量项目特定上下文',
                'continuous_adjustment': '标准随项目演进持续优化',
                'team_ownership': '团队对质量标准拥有共同所有权'
            },
            'core_principles': core_principles,
            'flexible_guidelines': flexible_guidelines
        }

    def __define_core_principles(self) -> List[str]:
        """定义核心原则"""
        return [
            '用户价值至上：所有标准服务于最终用户价值',
            '风险可控：质量决策基于风险评估和成本效益分析',
            '持续改进：标准应随团队成长和技术发展而演进',
            '透明可见：质量状态和标准应对所有成员清晰可见',
            '务实可行：标准必须在当前约束条件下可执行'
        ]

    def __create_flexible_guidelines(self, context: Dict) -> Dict:
        """创建灵活指南"""
        guidelines = {}

        experience_level = context.get('team_experience', 'beginner')
        project_type = context.get('project_type', 'business_application')
        time_constraints = context.get('time_constraints', 'normal')

        if experience_level == 'beginner':
            guidelines['code_review'] = '必须双人review，重点关注基础规范'
            guidelines['testing'] = '要求单元测试覆盖核心路径，集成测试覆盖主流程'
            guidelines['documentation'] = '要求详细的API文档和部署说明'
            guidelines['deployment'] = '必须通过CI/CD流水线，禁止手动部署'
        else:
            guidelines['code_review'] = '鼓励跨团队review，聚焦架构设计和业务逻辑'
            guidelines['testing'] = '追求测试金字塔平衡，强调集成和E2E测试价值'
            guidelines['documentation'] = '文档即代码，注重可维护性和自动生成'
            guidelines['deployment'] = '追求自动化部署，鼓励蓝绿部署和特性开关'

        if project_type == 'prototype':
            guidelines['quality_emphasis'] = '速度优先，质量保证基本可用性'
            guidelines['technical_debt'] = '允许可控的技术债务，但需明确偿还计划'
        elif project_type == 'core_system':
            guidelines['quality_emphasis'] = '稳定性优先，质量要求极其严格'
            guidelines['technical_debt'] = '技术债务零容忍，发现即修复'
        else:
            guidelines['quality_emphasis'] = '平衡发展，在速度和质量间寻找最优解'
            guidelines['technical_debt'] = '定期评估和偿还，保持健康度'

        if time_constraints == 'urgent':
            guidelines['scope_management'] = '聚焦最小可行质量，保障核心功能可靠'
            guidelines['quality_gates'] = '保留关键质量门禁，简化非核心检查'
        else:
            guidelines['scope_management'] = '追求卓越质量，在各方面达到较高标准'
            guidelines['quality_gates'] = '设置全面质量门禁，确保全方位质量'

        return guidelines


# 运行示例
if __name__ == "__main__":
    # 创建共识构建器实例
    consensus_builder = QualityStandardConsensus()

    # 定义团队上下文
    team_context = {
        'team_experience': 'beginner',
        'project_type': 'core_system',
        'time_constraints': 'normal'
    }

    # 构建团队共识
    result = consensus_builder.build_team_consensus(team_context)

    # 打印结果
    print("=== 团队质量标准共识 ===")
    print("\n绝对标准:")
    for key, value in result['absolute_standards'].items():
        print(f"  {key}: {value}")

    print("\n相对标准:")
    for key, value in result['relative_standards'].items():
        print(f"  {key}: {value}")

    print("\n核心原则:")
    for principle in result['core_principles']:
        print(f"  - {principle}")

    print("\n灵活指南:")
    for key, value in result['flexible_guidelines'].items():
        print(f"  {key}: {value}")

    # 测试不同团队配置
    print("\n" + "=" * 50)
    print("测试不同团队配置:")

    test_cases = [
        {'team_experience': 'expert', 'project_type': 'prototype', 'time_constraints': 'urgent'},
        {'team_experience': 'beginner', 'project_type': 'business_application', 'time_constraints': 'normal'},
    ]

    for i, context in enumerate(test_cases, 1):
        print(f"\n--- 测试案例 {i} ---")
        print(f"团队背景: {context}")
        result = consensus_builder.build_team_consensus(context)
        print("灵活指南:")
        for key, value in result['flexible_guidelines'].items():
            print(f"  {key}: {value}")