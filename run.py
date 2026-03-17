import pytest
import os


if __name__ == '__main__':
    pytest.main(
        ['-s', '-v', '--alluredir=./report/result','--clean-alluredir',
         '--junitxml=./report/results.xml'])

    # shutil.copy('./environment.xml', './report/result')
    # os.system(f'allure serve ./report/temp')
    os.system('allure generate report/result -o report/html --clean')
    os.system('allure open report/html')