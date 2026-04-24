import pytest
from unittest.mock import AsyncMock, MagicMock

from bot.rules import AdminRule, MinLengthRule


@pytest.mark.asyncio
async def test_admin_rule_allows_admin():
    rule = AdminRule(admin_ids=[100, 200])
    message = MagicMock()
    message.from_id = 100
    assert await rule.check(message) is True


@pytest.mark.asyncio
async def test_admin_rule_denies_non_admin():
    rule = AdminRule(admin_ids=[100, 200])
    message = MagicMock()
    message.from_id = 999
    assert await rule.check(message) is False


@pytest.mark.asyncio
async def test_min_length_rule_passes():
    rule = MinLengthRule(min_length=5)
    message = MagicMock()
    message.text = "Hello World"
    assert await rule.check(message) is True


@pytest.mark.asyncio
async def test_min_length_rule_fails():
    rule = MinLengthRule(min_length=10)
    message = MagicMock()
    message.text = "Hi"
    assert await rule.check(message) is False
