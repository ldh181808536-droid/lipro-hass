"""Manual refresh button for Lipro."""

from __future__ import annotations

from typing import TYPE_CHECKING

from homeassistant.components.button import ButtonEntity

from .entities.base import LiproEntity
from .helpers.platform import add_entry_entities

if TYPE_CHECKING:
    from homeassistant.core import HomeAssistant
    from homeassistant.helpers.entity_platform import AddEntitiesCallback

    from . import LiproConfigEntry
    from .core.device import LiproDevice
    from .runtime_types import LiproRuntimeCoordinator


async def async_setup_entry(
    hass: HomeAssistant,
    entry: LiproConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Lipro manual refresh buttons."""
    add_entry_entities(
        entry,
        async_add_entities,
        entity_builder=lambda coordinator: [
            LiproRefreshButton(coordinator, device)
            for device in coordinator.iter_devices()
        ],
    )


class LiproRefreshButton(LiproEntity, ButtonEntity):
    """Trigger an immediate Lipro cloud query."""

    _attr_name = "立即刷新"
    _attr_icon = "mdi:refresh"

    def __init__(
        self,
        coordinator: LiproRuntimeCoordinator,
        device: LiproDevice,
    ) -> None:
        super().__init__(coordinator, device, "manual_refresh")

    async def async_press(self) -> None:
        await self.runtime_coordinator.async_request_refresh()
