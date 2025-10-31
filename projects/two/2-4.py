class ToolHumanDebate:
    """工具 vs 人工辩论分析"""

    def analyze_balance(self, project_characteristics):
        """分析平衡点"""
        tool_advantages = self.__identify_tool_advantages(project_characteristics)
        human_advantages = self.__identify_human_advantages(project_characteristics)

        balance_ratio = self.__calculate_balance_ratio(project_characteristics)

        analysis = {
            'recommended_ratio': f"{balance_ratio['tool']}:{balance_ratio['human']}",
            'tool_strengths': tool_advantages,
            'human_strengths': human_advantages,
            'integration_strategy': self.__generate_integration_strategy(project_characteristics)
        }

        return analysis

    def __identify_tool_advantages(self, characteristics):
        """识别工具优势"""
        advantages = [
            "重复性任务的高效执行",
            "大规模代码的快速扫描",
            "客观一致的检查标准",
            "7x24小时持续运行",
            "精确的数值化度量"
        ]

        if characteristics.get('project_size') == 'large':
            advantages.append("快速全局分析")
        if characteristics.get('iteration_speed') == 'fast':
            advantages.append("即时反馈机制")
        if characteristics.get('team_size') == 'big':
            advantages.append("统一质量标准")

        return advantages

    def __identify_human_advantages(self, characteristics):
        """识别人工优势"""
        advantages = [
            "创造性测试场景设计",
            "用户体验直觉判断",
            "复杂业务逻辑推理",
            "上下文综合决策",
            "灵活适应变化"
        ]

        if characteristics.get('project_type') == 'innovative':
            advantages.append("探索性问题的发现")
        if characteristics.get('criticality') == 'high':
            advantages.append("风险评估和应急预案")
        if characteristics.get('requirements.txt.txt') == 'vague':
            advantages.append("模糊需求的澄清")

        return advantages

    def __calculate_balance_ratio(self, characteristics):
        """计算平衡比例"""
        base_ratio = {'tool': 50, 'human': 50}

        if characteristics.get('project_size') == 'large':
            base_ratio['tool'] += 20
        elif characteristics.get('project_size') == 'small':
            base_ratio['human'] += 10

        if characteristics.get('criticality') == 'high':
            base_ratio['tool'] += 10
            base_ratio['human'] += 10

        if characteristics.get('team_experience') == 'senior':
            base_ratio['human'] += 10
        elif characteristics.get('team_experience') == 'junior':
            base_ratio['tool'] += 15

        return base_ratio

    def __generate_integration_strategy(self, characteristics):
        """生成集成策略"""
        strategy = []

        strategy.append("建立分层质量门禁：工具负责基础检查，人工负责深度评审")
        strategy.append("利用工具生成质量报告，人工进行结果分析和决策")
        strategy.append("自动化重复测试用例，人工设计探索性测试场景")

        if characteristics.get('project_type') == 'legacy':
            strategy.append("逐步重构过程中，工具保障基础质量，人工负责架构优化")
        elif characteristics.get('project_type') == 'greenfield':
            strategy.append("项目初期人工主导设计，工具随项目成长逐步接入")

        return strategy

    def propose_hybrid_approach(self):
        """提出混合方案"""
        return {
            'automation_strategy': [
                "持续集成中的静态代码分析",
                "自动化回归测试套件",
                "代码覆盖率监控",
                "性能基准测试",
                "安全漏洞扫描"
            ],
            'human_expertise_focus': [
                "架构设计和评审",
                "复杂业务逻辑测试",
                "用户体验评估",
                "探索性测试",
                "代码审查中的设计讨论"
            ],
            'collaboration_patterns': [
                "工具发现问题，人工分析根因",
                "人工定义规则，工具批量执行",
                "工具提供数据，人工做出决策",
                "人工设计场景，工具自动化执行",
                "工具监控趋势，人工优化流程"
            ]
        }


# 测试代码
if __name__ == "__main__":
    debate = ToolHumanDebate()

    # 测试大型关键项目
    large_critical_project = {
        'project_size': 'large',
        'criticality': 'high',
        'team_experience': 'senior',
        'iteration_speed': 'fast',
        'project_type': 'legacy'
    }

    result = debate.analyze_balance(large_critical_project)
    print("大型关键项目分析结果:")
    print(f"推荐比例: {result['recommended_ratio']}")
    print("工具优势:", result['tool_strengths'])
    print("人工优势:", result['human_strengths'])
    print("集成策略:", result['integration_strategy'])

    print("\n混合方案:")
    hybrid = debate.propose_hybrid_approach()
    print("自动化策略:", hybrid['automation_strategy'])
    print("人工专注点:", hybrid['human_expertise_focus'])
    print("协作模式:", hybrid['collaboration_patterns'])