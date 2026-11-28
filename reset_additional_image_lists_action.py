# -*- coding: utf-8 -*-
"""Reset `additional-image-lists` to the known-good default URL."""
import xbmcaddon

ADDON_ID = "screensaver.kaster"
ADDITIONAL_LISTS_SETTING = "additional-image-lists"
ADDITIONAL_IMAGE_LIST_URL = (
    "https://raw.githubusercontent.com/guss77/chromecast-ambient-scapper/"
    "refs/heads/main/chromecast.json")

xbmcaddon.Addon(ADDON_ID).setSetting(ADDITIONAL_LISTS_SETTING,
                                     ADDITIONAL_IMAGE_LIST_URL)
