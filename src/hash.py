# Copyright (c) 2026 Daniel Patejdl
# SPDX-License-Identifier: MIT

import hashlib
import zlib
from collections.abc import Buffer
from enum import Enum, auto
from typing import assert_never


class HashType(Enum):
    CRC32 = auto()
    MD5 = auto()
    SHA1 = auto()
    SHA256 = auto()  # SHA-2
    SHA512 = auto()  # SHA-2
    SHA3_256 = auto()
    SHA3_512 = auto()


class Hash:
    @staticmethod
    def get(type: HashType, data: Buffer):
        """
        Calculates a hash value based on the given hash type and bytes-like object and returns the
        hash value as a hexadecimal number.

        :param type: The hash type.
        :type type: HashType
        :param data: The bytes-like object to be hashed.
        :type data: Buffer
        """
        match type:
            case HashType.CRC32:
                return zlib.crc32(data)
            case HashType.MD5:
                return hashlib.md5(data).hexdigest()
            case HashType.SHA1:
                return hashlib.sha1(data).hexdigest()
            case HashType.SHA256:
                return hashlib.sha256(data).hexdigest()
            case HashType.SHA512:
                return hashlib.sha512(data).hexdigest()
            case HashType.SHA3_256:
                return hashlib.sha3_256(data).hexdigest()
            case HashType.SHA3_512:
                return hashlib.sha3_512(data).hexdigest()
            case _:
                assert_never(type)
