"""
`ModelScopeClient.stream` 的测试用例。

通过 `httpx.MockTransport` 伪造网络请求，无需真实网络与 API Token。
"""

import asyncio

import httpx

from modelscope_api import ModelScopeClient


def _run(coro):
    return asyncio.run(coro)


def test_stream_merges_init_kwargs():
    """
    初始化客户端时传入的 kwargs 应被合并进流式请求。
    """
    async def main():
        received = {}

        def handler(request: httpx.Request) -> httpx.Response:
            received["headers"] = dict(request.headers)
            received["url"] = str(request.url)
            return httpx.Response(200, content=b"hello world")

        transport = httpx.MockTransport(handler)
        http_client = httpx.AsyncClient(transport=transport)

        client = ModelScopeClient(
            api_key="",  # 避免读取环境变量中的 Token
            http_client=http_client,
            headers={
                "user-agent": "test-agent",  # 避免动态生成 UA
                "X-Injected": "from-init",
            },
        )

        async with client.stream(method="GET", url="https://example.com/echo") as response:
            assert response.status_code == 200
            chunks = [chunk async for chunk in response.aiter_bytes()]

        assert b"".join(chunks) == b"hello world"
        assert received["url"] == "https://example.com/echo"
        assert received["headers"]["x-injected"] == "from-init"
        assert received["headers"]["user-agent"] == "test-agent"

        await http_client.aclose()

    _run(main())


def test_stream_call_kwargs_override_init_kwargs():
    """
    调用 stream 时传入的 kwargs 应覆盖初始化时的 kwargs。
    """
    async def main():
        received = {}

        def handler(request: httpx.Request) -> httpx.Response:
            received["headers"] = dict(request.headers)
            return httpx.Response(200, content=b"ok")

        transport = httpx.MockTransport(handler)
        http_client = httpx.AsyncClient(transport=transport)

        client = ModelScopeClient(
            api_key="",
            http_client=http_client,
            headers={"user-agent": "test-agent", "X-Test": "init"},
        )

        async with client.stream(
            method="POST",
            url="https://example.com/echo",
            headers={"X-Test": "call"},
            content=b"body",
        ) as response:
            await response.aread()

        assert received["headers"]["x-test"] == "call"

        await http_client.aclose()

    _run(main())


def test_stream_injects_api_key():
    """
    流式请求应携带 API Token 的 Authorization 头。
    """
    async def main():
        received = {}

        def handler(request: httpx.Request) -> httpx.Response:
            received["headers"] = dict(request.headers)
            return httpx.Response(200, content=b"ok")

        transport = httpx.MockTransport(handler)
        http_client = httpx.AsyncClient(transport=transport)

        client = ModelScopeClient(
            api_key="test-key",
            http_client=http_client,
            headers={"user-agent": "test-agent"},
        )

        async with client.stream(method="GET", url="https://example.com/echo") as response:
            await response.aread()

        assert received["headers"]["authorization"] == "Bearer test-key"

        await http_client.aclose()

    _run(main())


if __name__ == "__main__":
    test_stream_merges_init_kwargs()
    test_stream_call_kwargs_override_init_kwargs()
    test_stream_injects_api_key()
    print("All stream tests passed.")
