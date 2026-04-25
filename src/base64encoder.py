# Copyright (c) 2026 Daniel Patejdl
# SPDX-License-Identifier: MIT

import base64
from collections.abc import Buffer


class Base64Codec:
    """
    Simple class to encode a given bytes-like object to base64-encoded bytes object, and decode a
    given base64-encoded bytes object or a ASCII string.
    """

    @staticmethod
    def encode(s: Buffer) -> bytes:
        """
        Encode a bytes-like object to a base64-encoded bytes object.

        :param s: The bytes-like object.
        :type s: Buffer
        :return: The Base64-encoded bytes object.
        :rtype: bytes
        """
        return base64.b64encode(s)

    @staticmethod
    def decode(s: Buffer | str) -> bytes:
        """
        Decode a base64-encoded bytes object or ASCII string to a decoded bytes object.

        :param s: The base64-encoded bytes.
        :type s: Buffer | str
        :return: The decoded bytes.
        :rtype: bytes
        """
        return base64.b64decode(s)
