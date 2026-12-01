import asyncio
from pprint import pprint

from modelscope_api.models import StudioClient
from modelscope_api.exceptions import ModelScopeException

from _common import logger, log_passed


async def test_start_expired_studio(studio_client: StudioClient):
    """
    测试快速启动创空间。
    """
    logger.info("==== Test Start Expired Studio ====")

    studio = studio_client.get_studio("JerryWuModelScope/set-cookie-test")

    logger.info("查看创空间信息")
    studio_info = await studio.get_info()
    pprint(studio_info)

    logger.info("启动创空间")
    await studio.start_expired()
    logger.info("成功！")
