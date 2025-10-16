# Tractive Fixed Custom Component

This is a custom component that fixes the Tractive integration's unavailable wellness sensors issue.

**Domain:** `tractive_fixed` (will not conflict with the built-in `tractive` integration)

## Problem

Since September 1st, 2025, Tractive stopped pushing wellness data through their event stream API. This causes all wellness sensors (activity, sleep, calories, etc.) to report as unavailable.

## Solution

This custom component:
- Uses **Wolfhound905's fork** of aiotractive which includes the `health_overview()` method
- Polls wellness data every 5 minutes using a DataUpdateCoordinator
- Keeps event-based updates for hardware sensors (battery, tracker state) and position tracking

## Installation

### Option 1: Copy to Home Assistant

1. Copy the entire `custom_components/tractive_fixed` folder to your Home Assistant config directory:
   ```bash
   cp -r custom_components/tractive_fixed /path/to/homeassistant/config/custom_components/
   ```

2. Restart Home Assistant

3. Add the integration:
   - Go to Settings → Devices & Services → Add Integration
   - Search for "Tractive (Fixed)"
   - Configure with your Tractive credentials

**Note:** This will show up as "Tractive (Fixed)" and can coexist with the built-in Tractive integration.

### Option 2: HACS (if you package this)

If you want to distribute this via HACS:
1. Create a GitHub repository with the custom_components/tractive folder
2. Add a `hacs.json` file
3. Install via HACS custom repository

## How It Works

### Architecture

- **Hardware sensors** (battery, tracker state): Updated in real-time via WebSocket events
- **Wellness sensors** (activity, sleep, calories, etc.): Polled every 5 minutes via REST API
- **Position tracking**: Updated in real-time via WebSocket events
- **Switches**: Controlled via REST API

### Files Changed

1. **coordinator.py** (NEW): DataUpdateCoordinator for polling health data
2. **__init__.py**: Added coordinator initialization per tracker
3. **sensor.py**: Split sensors into event-based and coordinator-based
4. **manifest.json**: Updated to use Wolfhound905's fork
5. **Tests**: Updated to work with coordinator-based sensors

## Testing

After installation:
1. Remove your existing Tractive integration (Settings → Devices & Services → Tractive → Remove)
2. Restart Home Assistant
3. Re-add the Tractive integration
4. Verify that wellness sensors now show data instead of "unavailable"
5. Check that hardware sensors and position tracking still work

## Dependencies

This custom component uses:
- **aiotractive fork**: https://github.com/Wolfhound905/aiotractive (includes health_overview method)

## Differences from Official Integration

- Uses forked aiotractive library instead of official release
- Polls wellness data instead of receiving it via events
- Adds 5-minute polling interval (minimal impact)

## Migration Path

When the official aiotractive library and Home Assistant integration are updated:
1. Remove this custom component
2. Restart Home Assistant
3. The official integration will take over automatically
4. No reconfiguration needed

## Credits

- Original issue: https://github.com/home-assistant/core/issues/151651
- Wolfhound905's fork: https://github.com/Wolfhound905/aiotractive
- Tractive support team for API documentation
- Home Assistant Tractive integration maintainers: @Danielhiversen, @zhulik, @bieniu

## Related Issue

GitHub Issue: https://github.com/home-assistant/core/issues/151651

