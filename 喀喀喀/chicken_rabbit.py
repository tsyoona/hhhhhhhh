#!/usr/bin/env python3
"""
鸡兔同笼问题求解
已知总头数 heads 和总腿数 legs，求鸡和兔各多少只。
鸡有 2 条腿，兔有 4 条腿。
"""

def chicken_rabbit(heads: int, legs: int):
    """
    返回 (鸡数量, 兔数量)
    若无解则返回 None
    """
    # rabbit = (legs - 2 * heads) / 2
    rabbit = (legs - 2 * heads) // 2
    chicken = heads - rabbit

    # 验证解的合法性
    if (legs - 2 * heads) % 2 != 0 or rabbit < 0 or chicken < 0:
        return None
    if chicken * 2 + rabbit * 4 != legs:
        return None
    return chicken, rabbit


if __name__ == "__main__":
    heads = int(input("请输入总头数: "))
    legs = int(input("请输入总腿数: "))

    result = chicken_rabbit(heads, legs)
    if result:
        chicken, rabbit = result
        print(f"鸡有 {chicken} 只，兔有 {rabbit} 只。")
    else:
        print("无解！请检查输入的头数和腿数是否合理。")