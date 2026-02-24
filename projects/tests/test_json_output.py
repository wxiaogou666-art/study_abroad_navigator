"""测试 JSON 输出格式"""
import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.join(os.getenv("COZE_WORKSPACE_PATH", "/workspace/projects"), "src"))

from agents.agent import build_agent, extract_json
from langchain_core.messages import HumanMessage


def test_json_extraction():
    """测试 JSON 提取函数"""
    test_cases = [
        # 案例1: 纯 JSON
        ('[{"school_name": "柏林工业大学", "ranking": "QS #145"}]', '[{"school_name": "柏林工业大学", "ranking": "QS #145"}]'),
        
        # 案例2: 带 ```json 标记的 JSON
        ('```json\n[{"school_name": "柏林工业大学"}]\n```', '[{"school_name": "柏林工业大学"}]'),
        
        # 案例3: 带额外文字的 JSON
        ('这是一些前置文字\n[{"school_name": "柏林工业大学"}]\n这是一些后置文字', '[{"school_name": "柏林工业大学"}]'),
        
        # 案例4: 复杂 JSON
        ('```json\n[\n  {"school_name": "柏林工业大学", "ranking": "QS #145", "tuition": "免学费", "location": "柏林", "admission_difficulty": "中", "comment": "推荐理由"}\n]\n```', '[\n  {"school_name": "柏林工业大学", "ranking": "QS #145", "tuition": "免学费", "location": "柏林", "admission_difficulty": "中", "comment": "推荐理由"}\n]'),
    ]
    
    print("测试 JSON 提取函数...")
    all_passed = True
    for i, (input_text, expected) in enumerate(test_cases, 1):
        result = extract_json(input_text)
        try:
            import json
            # 解析验证
            result_json = json.loads(result)
            expected_json = json.loads(expected)
            if result_json == expected_json:
                print(f"✅ 测试案例 {i} 通过")
            else:
                print(f"❌ 测试案例 {i} 失败")
                print(f"   期望: {expected}")
                print(f"   实际: {result}")
                all_passed = False
        except Exception as e:
            print(f"❌ 测试案例 {i} 解析失败: {e}")
            print(f"   实际: {result}")
            all_passed = False
    
    return all_passed


if __name__ == "__main__":
    print("=" * 60)
    print("测试 JSON 输出格式")
    print("=" * 60)
    
    success = test_json_extraction()
    
    if success:
        print("\n✅ 所有测试通过！")
    else:
        print("\n❌ 部分测试失败")
        sys.exit(1)
