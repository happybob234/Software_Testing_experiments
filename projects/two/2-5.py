import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import warnings

warnings.filterwarnings('ignore')


class QualityTrendPredictor:
    """质量趋势预测器"""

    def __init__(self):
        self.model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.feature_engineer = QualityFeatureEngineer()
        self.is_trained = False

    def predict_quality_trend(self, historical_data):
        """预测质量趋势"""
        features, target = self.feature_engineer.prepare_data(historical_data)

        if len(features) < 10:
            return {"error": "数据量不足，需要至少10个时间点的数据"}

        X_train, X_test, y_train, y_test = train_test_split(
            features, target, test_size=0.2, random_state=42
        )

        self.model.fit(X_train, y_train)
        self.is_trained = True

        future_predictions = self.model.predict(X_test)
        train_predictions = self.model.predict(X_train)

        risk_indicators = self.__identify_risk_indicators(features)

        mae = mean_absolute_error(y_test, future_predictions)
        r2 = r2_score(y_test, future_predictions)

        quality_trend = "下降" if np.mean(future_predictions) < np.mean(train_predictions) else "稳定或上升"

        return {
            'predictions': future_predictions.tolist(),
            'actual_values': y_test.tolist(),
            'risk_indicators': risk_indicators,
            'model_performance': {
                'mean_absolute_error': round(mae, 3),
                'r2_score': round(r2, 3)
            },
            'quality_trend': quality_trend,
            'risk_level': '高' if len(risk_indicators) > 3 else '中' if len(risk_indicators) > 1 else '低'
        }

    def __identify_risk_indicators(self, features):
        """识别风险指标"""
        risk_indicators = []

        if self.is_trained and hasattr(self.model, 'feature_importances_'):
            feature_names = [
                '代码复杂度', '测试覆盖率', '缺陷密度', '代码重复率',
                '构建失败率', '评审通过率', '技术债务', '团队经验指数'
            ]

            feature_importance = dict(zip(feature_names, self.model.feature_importances_))

            sorted_features = sorted(feature_importance.items(), key=lambda x: x[1], reverse=True)

            for feature, importance in sorted_features[:3]:
                if importance > 0.1:
                    risk_indicators.append(f"{feature}(影响度:{importance:.3f})")

        return risk_indicators if risk_indicators else ["数据不足无法识别风险指标"]


class QualityFeatureEngineer:
    """质量特征工程师"""

    def prepare_data(self, data):
        """准备数据"""
        if data.empty:
            return pd.DataFrame(), pd.Series()

        features_data = []
        target_data = []

        for i in range(len(data) - 1):
            current_row = data.iloc[i]
            next_row = data.iloc[i + 1]

            features = {
                'code_complexity': current_row.get('code_complexity', np.random.uniform(5, 30)),
                'test_coverage': current_row.get('test_coverage', np.random.uniform(0.5, 0.95)),
                'defect_density': current_row.get('defect_density', np.random.uniform(0.1, 5.0)),
                'code_duplication': current_row.get('code_duplication', np.random.uniform(0.05, 0.3)),
                'build_failure_rate': current_row.get('build_failure_rate', np.random.uniform(0.01, 0.2)),
                'review_pass_rate': current_row.get('review_pass_rate', np.random.uniform(0.7, 0.98)),
                'technical_debt': current_row.get('technical_debt', np.random.uniform(1, 20)),
                'team_experience': current_row.get('team_experience', np.random.uniform(0.3, 1.0))
            }

            target = next_row.get('quality_score',
                                  self._calculate_quality_score(next_row) if not pd.isna(next_row.get('defect_density'))
                                  else np.random.uniform(60, 95))

            features_data.append(features)
            target_data.append(target)

        features_df = pd.DataFrame(features_data)
        target_series = pd.Series(target_data)

        return features_df, target_series

    def _calculate_quality_score(self, row):
        """计算质量评分"""
        base_score = 100
        penalties = 0

        if row.get('defect_density', 0) > 2:
            penalties += 20
        if row.get('code_complexity', 0) > 20:
            penalties += 15
        if row.get('test_coverage', 0) < 0.7:
            penalties += 10
        if row.get('build_failure_rate', 0) > 0.1:
            penalties += 10

        return max(50, base_score - penalties)


def generate_sample_data(num_samples=50):
    """生成示例数据"""
    dates = pd.date_range(start='2023-01-01', periods=num_samples, freq='W')

    data = []
    for i, date in enumerate(dates):
        row = {
            'date': date,
            'code_complexity': np.random.uniform(5, 25) + i * 0.1,
            'test_coverage': np.random.uniform(0.6, 0.9) - i * 0.002,
            'defect_density': np.random.uniform(0.5, 3.0) + i * 0.05,
            'code_duplication': np.random.uniform(0.05, 0.25) + i * 0.001,
            'build_failure_rate': np.random.uniform(0.02, 0.15) + i * 0.003,
            'review_pass_rate': np.random.uniform(0.75, 0.95) - i * 0.002,
            'technical_debt': np.random.uniform(2, 15) + i * 0.2,
            'team_experience': np.random.uniform(0.4, 0.9),
            'quality_score': 0
        }

        row['quality_score'] = 100 - (
                row['defect_density'] * 5 +
                max(0, row['code_complexity'] - 15) * 0.5 +
                (0.8 - row['test_coverage']) * 50 +
                row['build_failure_rate'] * 30
        )
        row['quality_score'] = max(50, min(95, row['quality_score']))

        data.append(row)

    return pd.DataFrame(data)


if __name__ == "__main__":
    print("=== 智能质量趋势预测系统 ===\n")

    sample_data = generate_sample_data(30)
    print("生成的示例数据（前5行）:")
    print(sample_data[['date', 'code_complexity', 'test_coverage', 'defect_density', 'quality_score']].head())

    predictor = QualityTrendPredictor()

    print("\n=== 开始质量趋势预测 ===\n")
    results = predictor.predict_quality_trend(sample_data)

    if 'error' in results:
        print(f"错误: {results['error']}")
    else:
        print(f"质量趋势: {results['quality_trend']}")
        print(f"风险等级: {results['risk_level']}")
        print(f"\n模型性能:")
        print(f"  平均绝对误差: {results['model_performance']['mean_absolute_error']}")
        print(f"  R²得分: {results['model_performance']['r2_score']}")

        print(f"\n主要风险指标:")
        for indicator in results['risk_indicators']:
            print(f"  - {indicator}")

        print(f"\n预测值 vs 实际值 (前10个):")
        for i, (pred, actual) in enumerate(zip(results['predictions'][:10], results['actual_values'][:10])):
            print(f"  第{i + 1}个: 预测={pred:.1f}, 实际={actual:.1f}, 误差={abs(pred - actual):.1f}")