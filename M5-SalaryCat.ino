#include <Arduino.h>
#include <M5Cardputer.h>

#include "salary_cat_animation.h"

constexpr uint16_t kBackground = TFT_WHITE;
constexpr uint32_t kFrameTimeMs = 40;

uint32_t lastFrameAt = 0;
uint8_t frameIndex = 0;

void drawFrame(uint8_t index) {
  const int32_t x = (M5Cardputer.Display.width() - SALARY_CAT_FRAME_WIDTH) / 2;
  const int32_t y = (M5Cardputer.Display.height() - SALARY_CAT_FRAME_HEIGHT) / 2;
  const uint16_t* frame = SALARY_CAT_FRAMES[index];

  M5Cardputer.Display.pushImage(x, y, SALARY_CAT_FRAME_WIDTH,
                                SALARY_CAT_FRAME_HEIGHT, frame);
}

void setup() {
  auto cfg = M5.config();
  M5Cardputer.begin(cfg, true);
  M5Cardputer.Display.setRotation(1);
  M5Cardputer.Display.setBrightness(180);
  M5Cardputer.Display.fillScreen(kBackground);

  drawFrame(frameIndex);
  lastFrameAt = millis();
}

void loop() {
  M5Cardputer.update();

  const uint32_t now = millis();
  if (now - lastFrameAt >= kFrameTimeMs) {
    lastFrameAt = now;
    frameIndex = (frameIndex + 1) % SALARY_CAT_FRAME_COUNT;
    drawFrame(frameIndex);
  }
}
