import asyncio
import gc
import json

from lib.config import Config
from lib.logger import Logger
from lib.singleton import Singleton


class Api(Singleton):
    def __init__(self) -> None:
        """Initialize the API client and load its configuration."""
        super().__init__()

        self._logger = Logger("API")

        config = Config().api

        self._base_url = config.get("url", "").rstrip("/")
        self._api_key = config.get("token", "")

    async def request(
        self, method: str, path: str, *, data: dict | None = None
    ) -> dict:
        gc.collect()

        writer, res = None, None

        try:
            body = json.dumps(data).encode("utf-8") if data is not None else b""

            self._logger.info(f"{method} - {path}")
            reader, writer = await self._open_stream(method, path, body=body)

            status_line = await reader.readline()
            parts = status_line.decode().split(" ", 2)

            if len(parts) < 2:
                raise OSError("Invalid HTTP status line")

            status = int(parts[1])
            headers = {}

            while True:
                line = await reader.readline()

                if not line or line == b"\r\n":
                    break

                key, sep, value = line.decode().partition(":")

                if sep:
                    key = key.strip().lower()
                    value = value.strip()

                    if key in headers:
                        headers[key] += ", " + value
                    else:
                        headers[key] = value

            if "chunked" in headers.get("transfer-encoding", "").lower():
                raw = await self._read_chunked(reader)
            elif "content-length" in headers:
                length = int(headers["content-length"])
                raw = await reader.readexactly(length) if length else b""
            else:
                raw = await reader.read()

            if status < 200 or status >= 300:
                raise OSError(f"HTTP Error {status}: {raw[:200]}")

            if not raw:
                return {}

            res = raw.decode("utf-8")
            self._logger.info(f"Success: {res}")
            return json.loads(res)

        except Exception as e:
            self._logger.error(f"Error {e}: {res}")
            raise

        finally:
            if writer is not None:
                writer.close()

                try:
                    await writer.wait_closed()
                except Exception:
                    pass

            gc.collect()

    async def get(self, path: str, *, query: dict | None = None) -> dict:
        if query:
            params = "&".join(f"{k!s}={v!s}" for k, v in query.items())
            path = f"{path}?{params}"

        return await self.request("GET", path)

    async def post(self, path: str, *, body: dict | None = None) -> dict:
        return await self.request("POST", path, data=body)

    async def _read_chunked(self, reader: asyncio.StreamReader) -> bytes:
        chunks = []

        while True:
            line = await reader.readline()

            if not line:
                raise OSError("Unexpected EOF in chunked response")

            size_str = line.strip().split(b";", 1)[0]

            try:
                size = int(size_str, 16)
            except ValueError:
                raise OSError("Invalid HTTP chunk size")

            if size == 0:
                # Consume trailer headers
                while True:
                    line = await reader.readline()

                    if not line or line == b"\r\n":
                        break

                break

            chunk = await reader.readexactly(size)
            await reader.readexactly(2)

            chunks.append(chunk)

        return b"".join(chunks)

    async def _open_stream(
        self,
        method: str,
        path: str,
        *,
        body: bytes = b"",
    ) -> tuple[asyncio.StreamReader, asyncio.StreamWriter]:

        host, port, req_path, is_ssl = self._parse_url(path)

        reader, writer = await asyncio.open_connection(
            host,
            port,
            ssl=is_ssl if is_ssl else None,
        )

        headers = [
            f"Host: {host}",
            f"Authorization: Bearer {self._api_key}",
            "Accept: application/json",
            "Connection: close",
        ]

        if body:
            headers.extend(
                [
                    "Content-Type: application/json",
                    f"Content-Length: {len(body)}",
                ]
            )

        request = (
            f"{method.upper()} {req_path} HTTP/1.1\r\n"
            + "\r\n".join(headers)
            + "\r\n\r\n"
        )

        writer.write(request.encode("utf-8"))

        if body:
            writer.write(body)

        await writer.drain()

        return reader, writer

    def _parse_url(self, path: str) -> tuple[str, int, str, bool]:
        """Parse the configured base URL and endpoint path.

        Args:
            path: API endpoint path.

        Returns:
            A tuple containing the hostname, port, request path, and SSL flag.
        """
        url = f"{self._base_url}/{path.lstrip('/')}"

        proto, sep, rest = url.partition("://")

        if not sep:
            raise ValueError("Invalid API URL")

        is_ssl = proto.lower() == "https"

        host_port, _, req_path = rest.partition("/")
        req_path = "/" + req_path

        if ":" in host_port:
            host, port_str = host_port.rsplit(":", 1)
            port = int(port_str)
        else:
            host = host_port
            port = 443 if is_ssl else 80

        return host, port, req_path, is_ssl
