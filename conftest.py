# -*- coding: utf-8 -*-
import time

import pytest




import warnings

from config.setting import dd_msg
from utils.baseUtil import remove_file
from utils.dingRobotUtil import send_dd_msg
from utils.yaml_util import yamlUtil

yfd = yamlUtil()


@pytest.fixture(scope="session", autouse=True)
def clear_extract():
    # 禁用HTTPS告警，ResourceWarning
    warnings.simplefilter('ignore', ResourceWarning)

    yfd.clear_yaml_data()
    remove_file("./report/temp", ['json', 'txt', 'attach', 'properties'])


def generate_test_summary(terminalreporter):
    """生成测试结果摘要字符串"""
    total = terminalreporter._numcollected
    passed = len(terminalreporter.stats.get('passed', []))
    failed = len(terminalreporter.stats.get('failed', []))
    error = len(terminalreporter.stats.get('error', []))
    skipped = len(terminalreporter.stats.get('skipped', []))

    # 修复时间计算
    try:
        start_time = terminalreporter._session_start
        # 如果 start_time 是 datetime 对象
        if hasattr(start_time, 'timestamp'):
            duration = time.time() - start_time.timestamp()
        else:
            # 如果已经是时间戳
            duration = time.time() - float(start_time)
    except (AttributeError, TypeError, ValueError):
        # 如果获取失败，尝试使用其他属性
        if hasattr(terminalreporter, '_sessionstarttime'):
            duration = time.time() - terminalreporter._sessionstarttime
        else:
            duration = 0

    summary = f"""
    ========== 自动化测试结果通知 ==========
    
    测试用例总数：{total}
    测试通过数：{passed}
    测试失败数：{failed}
    错误数量：{error}
    跳过执行数量：{skipped}
    执行总时长：{duration:.2f} 秒
    
    ====================================
    """
    print(summary)
    return summary


def pytest_terminal_summary(terminalreporter, exitstatus, config):
    """自动收集pytest框架执行的测试结果并打印摘要信息"""
    summary = generate_test_summary(terminalreporter)
    if dd_msg:
        send_dd_msg(summary)
