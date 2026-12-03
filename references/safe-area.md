# HTML PPT Safe Area Standard v1

## 1. 适用范围

所有 16:9 HTML PPT deck 默认使用 1920×1080 画布。安全区约束适用于文字、图片、图表、图标、按钮和其他承载信息的元素。

原则：**背景可出血，内容不出血。**

## 2. 固定安全边距

| 方向 | 最小留白 | 百分比近似 |
|---|---:|---:|
| 左 | 160px | 8.33vw |
| 右 | 160px | 8.33vw |
| 上 | 96px | 8.89vh |
| 下 | 96px | 8.89vh |

1920×1080 下，信息内容只能放在：

```text
x = 160px … 1760px
y = 96px  … 984px
```

## 3. 推荐 HTML 结构

```html
<section class="slide">
  <div class="safe-zone">
    <!-- 文字、图片、图表和交互元素只能放这里 -->
  </div>
</section>
```

```css
.slide {
  position: relative;
  width: 100vw;
  aspect-ratio: 16 / 9;
  overflow: hidden;
}

.safe-zone {
  position: absolute;
  inset: 8.89vh 8.33vw;
  overflow: hidden;
}
```

## 4. 允许与禁止

允许越过安全区：纯色背景、渐变、无语义纹理和不承载信息的光效。

禁止越过安全区：标题、正文、页码、Logo、人物主体、图表、按钮、交互提示和任何会影响理解的信息元素。

## 5. 验收规则

- 元素左边界不得小于 `160px`。
- 元素右边界不得大于 `1760px`。
- 元素上边界不得小于 `96px`。
- 元素下边界不得大于 `984px`。
- 导出到其他尺寸时按视口比例换算，不使用固定像素硬编码。
- 视觉验收时额外检查标题、中文字体、动画首帧和缩放后的裁切。
