"""Coordinator for polling Tractive health data."""

from __future__ import annotations

from datetime import timedelta
import logging
from typing import Any

import aiotractive

from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import DOMAIN

_LOGGER = logging.getLogger(__name__)

# Poll health data every 5 minutes (minimum for cloud services per repo guidelines)
UPDATE_INTERVAL = timedelta(minutes=5)


class TractiveHealthDataUpdateCoordinator(DataUpdateCoordinator[dict[str, Any]]):
    """Class to manage fetching Tractive health data."""

    def __init__(
        self, hass: HomeAssistant, tracker: aiotractive.tracker.Tracker, pet_id: str
    ) -> None:
        """Initialize the coordinator."""
        super().__init__(
            hass,
            _LOGGER,
            name=f"{DOMAIN}_health_{pet_id}",
            update_interval=UPDATE_INTERVAL,
        )
        self.tracker = tracker
        self.pet_id = pet_id

    async def _async_update_data(self) -> dict[str, Any]:
        """Fetch health data from Tractive API."""
        try:
            # Call health_overview endpoint
            # This requires Wolfhound905's fork or newer version of aiotractive
            health_data = await self.tracker.health_overview()
            
            # Transform the health data to match the format expected by sensors
            # The health_overview endpoint returns similar data to wellness_overview event
            return {
                "activity_label": health_data.get("wellness", {}).get("activity_label"),
                "calories": health_data.get("activity", {}).get("calories"),
                "daily_goal": health_data.get("activity", {}).get("minutes_goal"),
                "minutes_active": health_data.get("activity", {}).get("minutes_active"),
                "minutes_day_sleep": (
                    health_data.get("sleep", {}).get("minutes_day_sleep")
                    if isinstance(health_data.get("sleep"), dict)
                    else None
                ),
                "minutes_night_sleep": (
                    health_data.get("sleep", {}).get("minutes_night_sleep")
                    if isinstance(health_data.get("sleep"), dict)
                    else None
                ),
                "minutes_rest": health_data.get("activity", {}).get("minutes_rest"),
                "sleep_label": health_data.get("wellness", {}).get("sleep_label"),
            }
        except aiotractive.exceptions.TractiveError as err:
            raise UpdateFailed(f"Error fetching health data: {err}") from err

