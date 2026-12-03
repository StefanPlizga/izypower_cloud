from datetime import timedelta

DOMAIN = "izypower_cloud"
DEFAULT_SCAN_INTERVAL = timedelta(minutes=3)

HOSTNAME = "application.izypowercloud.fr"
BASE_URL = f"https://{HOSTNAME}/photo_voltaic"

LOGIN_URL = f"{BASE_URL}/api/login"
STATIONS_URL = f"{BASE_URL}/api/powerStations/page"
DEVICE_PAGE_URL_TEMPLATE = f"{BASE_URL}/api/device/page?powerId={{component_id}}&deviceType={{device_type}}&page={{page}}&limit={{limit}}"
COMPONENT_URL_TEMPLATE = f"{BASE_URL}/api/component/{{component_id}}?searchTime={{date}}"
STATION_INFO_URL_TEMPLATE = f"{BASE_URL}/api/v3/powerStations/info/{{component_id}}"
STATION_LIVE_MODE_URL_TEMPLATE = f"{BASE_URL}/api/v3/powerStations/fastData/{{component_id}}"
DEVICE_LIVE_MODE_URL_TEMPLATE = f"{BASE_URL}/api/v3/device/fastData/{{serial_number}}"
REPORT_URL_TEMPLATE = f"{BASE_URL}/api/report/v2/powerStations/data/{{component_id}}?timeType={{time_type}}&dataFlag=energy&searchTime={{date}}"
LAYOUT_POWER_URL_TEMPLATE = f"{BASE_URL}/api/report/layoutPower/{{component_id}}?searchTime={{date}}&isV2={{is_v2}}"
DEVICE_WIFI_URL_TEMPLATE = f"{BASE_URL}/api/v3/device/wifi/{{serial_number}}"
BATTERY_LINKS_URL_TEMPLATE = f"{BASE_URL}/izy/v2/battery/{{serial_number}}"
DEVICE_TEMP_URL_TEMPLATE = f"{BASE_URL}/api/report/device/data/{{serial_number}}?searchTime={{date}}&timeType=day&dataFlag=temp"
DEVICE_UPGRADE_URL_TEMPLATE = f"{BASE_URL}/api/v3/device/upgrade/{{station_id}}"
METER_BASE_INFO_URL_TEMPLATE = f"{BASE_URL}/api/v2/device/baseInfo/{{device_id}}"
METER_DATA_URL_TEMPLATE = f"{BASE_URL}/izy/v2/meter/{{serial_number}}"
EVSE_DATA_URL_TEMPLATE = f"{BASE_URL}/izy/v2/ev/{{serial_number}}"
EVSE_CHARGE_POWER_URL_TEMPLATE = f"{BASE_URL}/api/v2/device/ev/chargePower/{{serial_number}}"
EVSE_MODE_URL_TEMPLATE = f"{BASE_URL}/api/v2/device/ev/mode/{{serial_number}}"
EVSE_INTELLIGENT_VALUE_URL_TEMPLATE = f"{BASE_URL}/api/v2/device/ev/intelligentValue/V2/{{serial_number}}"
EVSE_POWER_DERATE_URL_TEMPLATE = f"{BASE_URL}/api/v2/device/ev/powerDerate/{{serial_number}}"
EVSE_STATE_URL_TEMPLATE = f"{BASE_URL}/api/v2/device/ev/state/{{serial_number}}"
EVSE_PRIORITY_URL_TEMPLATE = f"{BASE_URL}/api/v2/device/ev/priority/V2/{{station_id}}"
METER_CONTROL_URL_TEMPLATE = f"{BASE_URL}/api/v2/device/meter/control/{{serial_number}}"
BATTERY_LED_URL_TEMPLATE = f"{BASE_URL}/api/v2/device/yz/battery/led/{{serial_number}}"
BATTERY_CMD_URL_TEMPLATE = f"{BASE_URL}/api/v2/device/cmd/{{serial_number}}"
BATTERY_TOGGLE_OFFGRID_URL_TEMPLATE = f"{BASE_URL}/api/v2/device/yz/battery/toggleOffGrid/{{serial_number}}"
BATTERY_OFFGRID_URL_TEMPLATE = f"{BASE_URL}/api/v2/device/yz/battery/offGrid/{{serial_number}}"
BATTERY_TOGGLE_FULLCHARGE_DAYS_URL_TEMPLATE = f"{BASE_URL}/api/v2/device/yz/battery/toggleFullChargeDays/{{serial_number}}"
BATTERY_FULLCHARGE_DAYS_URL_TEMPLATE = f"{BASE_URL}/api/v2/device/yz/battery/fullChargeDays/{{serial_number}}"
BATTERY_FULLCHARGE_TIME_URL_TEMPLATE = f"{BASE_URL}/api/v2/device/yz/battery/fullChargeTime/{{serial_number}}"
BATTERY_MIN_SOC_URL_TEMPLATE = f"{BASE_URL}/api/v2/device/yz/battery/min_soc/{{serial_number}}"
BATTERY_POWER_URL_TEMPLATE = f"{BASE_URL}/api/v2/device/yz/battery/power/{{serial_number}}"
BATTERY_MODE_URL_TEMPLATE = f"{BASE_URL}/api/v2/device/yz/battery/mode/{{serial_number}}"
BATTERY_MANUAL_MODE_VALUE_URL_TEMPLATE = f"{BASE_URL}/api/v2/device/yz/battery/manual_mode_value/{{serial_number}}"

TOKEN_HEADER = "x-tts-access-token"
APP_PLATFORM_HEADER = "izy"

ENTITY_ID_PREFIX = "izypower_cloud"
DISPLAY_NAME_PREFIX = "Isypower Cloud"

# Set to True to allow devices to be removed directly from Home Assistant.
ALLOW_REMOVE_DEVICES = False
