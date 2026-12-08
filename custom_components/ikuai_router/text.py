"""iKuai Router 文本平台（MAC 输入框）。

配合按钮使用：在输入框里填 MAC（支持逗号/空格分隔多个，
横杠/点分格式自动转冒号），然后按「拉黑 / 解封」按钮即可，
不用去翻开发者工具调服务。
"""
from __future__ import annotations

from typing import Any

from homeassistant.components.text import TextEntity, TextMode
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.restore_state import RestoreEntity

from .coordinator import IkuaiCoordinator
from .entity import IkuaiEntity, security_device


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    coordinator: IkuaiCoordinator = entry.runtime_data
    async_add_entities([IkuaiMacInputText(coordinator)])


class IkuaiMacInputText(IkuaiEntity, TextEntity, RestoreEntity):
    """MAC 输入框，值存到协调器供按钮读取。"""

    _attr_native_max = 255
    _attr_mode = TextMode.TEXT

    def __init__(self, coordinator: IkuaiCoordinator) -> None:
        super().__init__(coordinator, security_device(coordinator), "mac_input")
        self._attr_translation_key = "mac_input"
        self._mac_value: str | None = None

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        if (last := await self.async_get_last_state()) is not None and last.state not in (
            "unknown",
            "unavailable",
        ):
            self._mac_value = last.state
            self.coordinator.mac_input = last.state

    @property
    def native_value(self) -> str | None:
        # 不读 _attr_native_value：HA Entity 对 _attr_* 有内部缓存机制，
        # 自定义 property 里读它会触发 __attr_* 名字改写 AttributeError
        return self._mac_value

    async def async_set_value(self, value: str) -> None:
        self._mac_value = value
        self.coordinator.mac_input = value
        self.async_write_ha_state()

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        macs = [m for m in _parse_macs(self.coordinator.mac_input)]
        return {"macs": macs or None}


def _parse_macs(raw: str | None) -> list[str]:
    """拆出输入框里的 MAC（横杠/点分统一转冒号小写）。"""
    from .coordinator import normalize_mac

    if not raw:
        return []
    seen: list[str] = []
    for token in raw.replace(";", ",").replace("，", ",").split(","):
        for part in token.split():
            mac = normalize_mac(part)
            if mac and len(mac.replace(":", "")) == 12 and mac not in seen:
                seen.append(mac)
    return seen
