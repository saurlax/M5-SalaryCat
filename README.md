# M5-SalaryCat

Display a full-color Salary Cat animation on the built-in screen of an M5Stack Cardputer ADV.

The project stores the source animation as a GIF and converts it into an RGB565 `PROGMEM` header for use with the Arduino `M5Cardputer` library.

## Hardware

- Device: M5Stack Cardputer ADV
- MCU: ESP32-S3
- LCD: 1.14 inch ST7789V2 TFT, 240 x 135
- LCD pins from official PinMap: BL GPIO38, RST GPIO33, DC GPIO34, MOSI GPIO35, SCLK GPIO36, CS GPIO37

The sketch uses the `M5Cardputer` library, so these LCD pins are initialized by the board library.

## Requirements

- Arduino IDE 2.x or Arduino CLI
- ESP32 board package
- `M5Cardputer` Arduino library

## Build With Arduino IDE

1. Install the ESP32 board package.
2. Install the `M5Cardputer` library from Library Manager.
3. Open `M5-SalaryCat.ino`.
4. Select `M5Cardputer`. If your IDE has a dedicated Cardputer ADV entry, use that instead.
5. Upload.

## Arduino CLI

Compile:

```powershell
arduino-cli --config-file .\arduino-cli.yaml compile --fqbn "esp32:esp32:m5stack_cardputer:FlashSize=8M,PartitionScheme=default_8MB" .
```

Upload, replacing `COM9` with the detected device port:

```powershell
arduino-cli --config-file .\arduino-cli.yaml upload -p COM9 --fqbn "esp32:esp32:m5stack_cardputer:FlashSize=8M,PartitionScheme=default_8MB" .
```

The `FlashSize=8M` and `PartitionScheme=default_8MB` options are used because the full-color animation header is larger than the default 1.2 MB application partition.

## Regenerate Animation Header

The animation source is `assets/jumping.gif`. Regenerate `salary_cat_animation.h` after changing the GIF:

```powershell
python .\tools\gif_to_rgb565_header.py .\assets\jumping.gif -o .\salary_cat_animation.h --size 124 --symbol SALARY_CAT
```

The generated header is committed so the sketch can be built without running the converter first.

## Credits And Usage

The included animation is converted from `Lumi-arta/desktop_cat/gifs/jumping.gif`.

Salary Cat / Yuexin Miao (`月薪喵`) is a third-party character/sticker IP. Public reposts and derivative listings describe the character as attribution-required and non-commercial; one derivative listing marks the work as `BY-NC` and notes that the original author declared commercial use forbidden. This repository is intended for personal, non-commercial use only. Do not sell hardware, firmware, stickers, files, or other derivatives containing this character without permission from the rights holder.

- https://www.douyin.com/shipin/7644740477803038729
- https://3dgo.app/models/makerworld/2867102
- https://github.com/Lumi-arta/desktop_cat/blob/main/gifs/jumping.gif
