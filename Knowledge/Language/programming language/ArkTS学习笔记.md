---
id: note-20260503-itwe
title: ArkTS学习笔记
type: note
tags:
- programming
concepts: []
related: []
source: user
created_at: '20260503'
updated_at: '20260503'
confidence: 1.0
summary: ''
---

# ArkTS 学习笔记

## 一、ArkTS 概述

ArkTS 是华为 HarmonyOS 生态的主力应用开发语言，基于 TypeScript 扩展，融合了声明式 UI、状态管理和组件化等现代框架理念。ArkTS 在标准 TypeScript 基础上增加了 ArkUI 框架的声明式开发范式，并针对高性能场景做了静态类型优化。

**核心特性**：
- 基于 TypeScript，语法与 TS/JS 高度兼容
- 声明式 UI 范式（类 SwiftUI/Jetpack Compose）
- 内置状态管理机制（@State, @Prop, @Link 等）
- 组件化架构，支持自定义组件
- 严格的静态类型检查，编译期消除一类错误

## 二、类型系统

### 2.1 基础类型

```typescript
// 基本类型
let name: string = 'HarmonyOS';
let version: number = 5.0;
let released: boolean = true;

// 类型推断
let autoType = 'inferred as string';
let count = 42;

// 联合类型
type Status = 'idle' | 'loading' | 'success' | 'error';
let currentStatus: Status = 'idle';

// 数组
let items: string[] = ['a', 'b', 'c'];
let nums: Array<number> = [1, 2, 3];

// 元组
let pair: [string, number] = ['HarmonyOS', 5];

// 枚举
enum Color {
  Red = '#FF0000',
  Green = '#00FF00',
  Blue = '#0000FF'
}
```

### 2.2 接口与类型别名

```typescript
// 接口
interface User {
  readonly id: number;
  name: string;
  email?: string;        // 可选属性
}

// 类型别名
type Point = {
  x: number;
  y: number;
};

// 函数类型
type Callback = (data: string) => void;

// 泛型接口
interface Response<T> {
  code: number;
  data: T;
  message: string;
}
```

### 2.3 函数

```typescript
// 标准函数
function add(a: number, b: number): number {
  return a + b;
}

// 箭头函数
const multiply = (a: number, b: number): number => a * b;

// 可选参数 & 默认值
function greet(name: string, title?: string, greeting: string = 'Hello'): string {
  return `${greeting}, ${title ?? ''} ${name}`;
}

// 剩余参数
function sum(...numbers: number[]): number {
  return numbers.reduce((acc, n) => acc + n, 0);
}
```

## 三、声明式 UI

### 3.1 基本结构

```typescript
@Entry
@Component
struct HelloPage {
  @State message: string = 'Hello ArkTS!';

  build() {
    Column() {
      Text(this.message)
        .fontSize(24)
        .fontWeight(FontWeight.Bold)
        .fontColor('#333333')

      Button('Click Me')
        .onClick(() => {
          this.message = 'Clicked!';
        })
        .margin({ top: 16 })
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
  }
}
```

**关键注解**：
- `@Entry`：标记为页面入口
- `@Component`：声明为自定义组件
- `build()`：声明式描述 UI，返回一个根组件

### 3.2 布局组件

```typescript
// Column：垂直布局
Column({ space: 16 }) {
  Text('Item 1')
  Text('Item 2')
}

// Row：水平布局
Row({ space: 8 }) {
  Image($r('app.media.icon'))
  Text('Title')
}

// Flex：弹性布局
Flex({ direction: FlexDirection.Row, wrap: FlexWrap.Wrap }) { ... }

// Grid：网格布局
Grid() {
  ForEach(this.items, (item: string) => {
    GridItem() { Text(item) }
  })
}

// Stack：层叠布局
Stack({ alignContent: Alignment.BottomEnd }) {
  Image($r('app.media.background'))
  Text('Overlay Text')
}
```

### 3.3 常用基础组件

| 组件 | 功能 | 常用属性 |
|:---|:---|:---|
| `Text` | 文本显示 | fontSize, fontColor, fontWeight, maxLines, textAlign |
| `Image` | 图片显示 | width, height, objectFit, borderRadius |
| `Button` | 按钮 | type, fontSize, onClick |
| `TextInput` | 文本输入 | placeholder, type, onChange |
| `List` | 滚动列表 | space, scrollBar |
| `Swiper` | 轮播组件 | autoPlay, interval, indicator |
| `Scroll` | 可滚动容器 | scrollable |
| `Progress` | 进度条 | value, type |
| `Toggle` | 开关 | isOn, onChange |
| `Slider` | 滑块 | min, max, value |
| `Divider` | 分割线 | vertical, color |

### 3.4 条件渲染与循环

```typescript
// 条件渲染
if (this.isLoggedIn) {
  Text('Welcome back!')
} else {
  Button('Login')
}

// 循环渲染
ForEach(this.todoList, (item: TodoItem, index: number) => {
  ListItem() {
    Text(item.title)
  }
}, (item: TodoItem) => item.id.toString())  // 必须提供 key
```

## 四、组件化

### 4.1 自定义组件

```typescript
@Component
struct UserCard {
  // 外部传入参数
  @Prop name: string = '';
  @Prop avatar: Resource = $r('app.media.default_avatar');

  // 内部状态
  @State isExpanded: boolean = false;

  // 构建函数
  build() {
    Column() {
      Row() {
        Image(this.avatar)
          .width(48)
          .height(48)
          .borderRadius(24)
        Text(this.name)
          .fontSize(16)
          .margin({ left: 12 })
      }
      .onClick(() => {
        this.isExpanded = !this.isExpanded;
      })

      if (this.isExpanded) {
        Text('Detail information...')
          .margin({ top: 8 })
      }
    }
    .padding(16)
    .backgroundColor('#F5F5F5')
    .borderRadius(8)
  }
}

// 使用
@Entry
@Component
struct Page {
  build() {
    Column() {
      UserCard({ name: 'Alice' })
      UserCard({ name: 'Bob', avatar: $r('app.media.bob_avatar') })
    }
  }
}
```

### 4.2 组件通信

```typescript
// 子组件
@Component
struct Counter {
  @Link count: number;  // 双向绑定

  build() {
    Row() {
      Button('-').onClick(() => this.count--)
      Text(this.count.toString()).margin({ left: 8, right: 8 })
      Button('+').onClick(() => this.count++)
    }
  }
}

// 父组件
@Entry
@Component
struct Parent {
  @State count: number = 0;

  build() {
    Column() {
      Text(`Count: ${this.count}`)
      Counter({ count: $count })  // $ 语法建立双向绑定
    }
  }
}
```

### 4.3 @Builder 构建函数

```typescript
// 全局 @Builder
@Builder function MyButton(text: string, action: () => void) {
  Button(text)
    .width(120)
    .height(40)
    .onClick(action)
}

// 组件内 @Builder
@Component
struct Demo {
  @Builder itemView(item: string) {
    Text(item)
      .padding(8)
      .backgroundColor('#E0E0E0')
      .borderRadius(4)
  }

  build() {
    Column() {
      this.itemView('Item A')
      this.itemView('Item B')
    }
  }
}
```

## 五、状态管理

ArkTS 提供了一套精细的状态管理装饰器，控制数据变化时的 UI 刷新范围。

### 5.1 状态装饰器速查

| 装饰器 | 作用 | 数据流向 | 场景 |
|:---|:---|:---|:---|
| `@State` | 组件内状态 | 组件内部 | 组件自身的可变状态 |
| `@Prop` | 父→子单向传递 | 父→子 | 子组件接收只读数据 |
| `@Link` | 父↔子双向绑定 | 双向 | 子组件需修改父状态 |
| `@Provide` | 跨层级提供 | 祖先→所有后代 | 全局主题、用户信息 |
| `@Consume` | 跨层级消费 | 后代←祖先 | 接收 @Provide 数据 |
| `@ObjectLink` | 对象引用绑定 | 双向 | 复杂对象的子组件修改 |
| `@Observed` | 标记可观察类 | — | 与 @ObjectLink 配合 |
| `@StorageLink` | AppStorage 双向 | 全局 | 跨页面共享 |
| `@StorageProp` | AppStorage 单向 | 全局 | 跨页面只读 |
| `@Watch` | 状态变化回调 | — | 监听特定状态变化 |

### 5.2 状态管理示例

```typescript
// 跨层级：@Provide + @Consume
@Component
struct GrandParent {
  @Provide('theme') theme: string = 'light';

  build() {
    Column() {
      Text(`Theme: ${this.theme}`)
      Parent()
      Button('Toggle').onClick(() => {
        this.theme = this.theme === 'light' ? 'dark' : 'light';
      })
    }
  }
}

@Component
struct Parent {
  build() {
    Child()
  }
}

@Component
struct Child {
  @Consume('theme') theme: string;

  build() {
    Text(`Current theme: ${this.theme}`)
  }
}
```

### 5.3 @Observed 与 @ObjectLink

```typescript
@Observed
class UserProfile {
  name: string;
  age: number;
  constructor(name: string, age: number) {
    this.name = name;
    this.age = age;
  }
}

@Component
struct UserDisplay {
  @ObjectLink profile: UserProfile;

  build() {
    Column() {
      Text(this.profile.name)
      Text(this.profile.age.toString())
      Button('Age++').onClick(() => {
        this.profile.age++;  // 自动触发 UI 更新
      })
    }
  }
}
```

### 5.4 @Watch 监听

```typescript
@Component
struct SearchBar {
  @State @Watch('onQueryChange') query: string = '';

  onQueryChange(propName: string): void {
    console.info(`${propName} changed to: ${this.query}`);
    // 触发搜索请求
  }

  build() {
    TextInput({ placeholder: 'Search...' })
      .onChange((value: string) => {
        this.query = value;
      })
  }
}
```

## 六、页面路由与导航

```typescript
// 页面跳转
import router from '@ohos.router';

// 跳转到指定页面
router.pushUrl({
  url: 'pages/DetailPage',
  params: { id: 123 }
});

// 返回
router.back();

// 替换当前页面
router.replaceUrl({ url: 'pages/LoginPage' });

// 获取传入参数
let params = router.getParams() as Record<string, Object>;
```

### 自定义导航组件

```typescript
@Component
struct NavBar {
  @Prop title: string;
  private onBack?: () => void;

  build() {
    Row() {
      Button('←')
        .onClick(() => {
          this.onBack?.() ?? router.back();
        })
      Text(this.title)
        .fontSize(18)
        .fontWeight(FontWeight.Medium)
        .layoutWeight(1)
        .textAlign(TextAlign.Center)
    }
    .width('100%')
    .height(48)
    .padding({ left: 16, right: 16 })
  }
}
```

## 七、生命周期

### 页面生命周期

| 回调 | 触发时机 |
|:---|:---|
| `onPageShow()` | 页面显示时 |
| `onPageHide()` | 页面隐藏时 |
| `onBackPress()` | 用户按返回键时 |

### 组件生命周期

| 回调 | 触发时机 |
|:---|:---|
| `aboutToAppear()` | 组件即将出现 |
| `aboutToDisappear()` | 组件即将销毁 |
| `onDidBuild()` | build 执行完成后 |

```typescript
@Entry
@Component
struct LifecycleDemo {
  @State data: string = '';

  aboutToAppear(): void {
    console.info('Component about to appear');
    // 初始化数据，订阅事件
    this.loadData();
  }

  aboutToDisappear(): void {
    console.info('Component about to disappear');
    // 清理资源，取消订阅
  }

  onPageShow(): void {
    console.info('Page shown');
  }

  onPageHide(): void {
    console.info('Page hidden');
  }

  onBackPress(): boolean | void {
    // 返回 true 表示拦截返回事件
    return true;
  }

  async loadData(): Promise<void> {
    // 异步加载数据
    this.data = 'Loaded';
  }

  build() {
    Column() {
      Text(this.data)
    }
  }
}
```

## 八、网络请求

```typescript
import http from '@ohos.net.http';

// GET 请求
async function fetchGet(url: string): Promise<string> {
  let httpRequest = http.createHttp();
  try {
    let response = await httpRequest.request(url, {
      method: http.RequestMethod.GET,
      header: { 'Content-Type': 'application/json' },
      connectTimeout: 10000,
      readTimeout: 10000
    });
    return response.result as string;
  } finally {
    httpRequest.destroy();
  }
}

// POST 请求
async function fetchPost(url: string, body: Object): Promise<string> {
  let httpRequest = http.createHttp();
  try {
    let response = await httpRequest.request(url, {
      method: http.RequestMethod.POST,
      header: { 'Content-Type': 'application/json' },
      extraData: body
    });
    return response.result as string;
  } finally {
    httpRequest.destroy();
  }
}
```

## 九、数据持久化

```typescript
import preferences from '@ohos.data.preferences';

// 存储
async function saveData(key: string, value: string): Promise<void> {
  let prefs = await preferences.getPreferences(getContext(), 'my_store');
  await prefs.put(key, value);
  await prefs.flush();
}

// 读取
async function loadData(key: string): Promise<string> {
  let prefs = await preferences.getPreferences(getContext(), 'my_store');
  return await prefs.get(key, '') as string;
}

// 关系型数据库
import relationalStore from '@ohos.data.relationalStore';
// 使用 RdbStore 进行 CRUD 操作
```

## 十、项目结构

```
entry/
├── src/
│   └── main/
│       ├── ets/
│       │   ├── entryability/       # 应用入口
│       │   ├── pages/              # 页面
│       │   ├── components/         # 自定义组件
│       │   ├── model/              # 数据模型
│       │   ├── utils/              # 工具函数
│       │   └── viewmodel/          # 视图模型
│       ├── resources/
│       │   ├── base/
│       │   │   ├── element/        # 字符串/颜色资源
│       │   │   ├── media/          # 图片/图标资源
│       │   │   └── profile/        # 配置文件
│       │   └── rawfile/            # 原始文件
│       └── module.json5            # 模块配置
└── build-profile.json5             # 构建配置
```

## 十一、最佳实践

1. **状态最小化**：将 @State 放在尽可能深的组件中，避免不必要的重建
2. **Key 生成器**：ForEach 的 key 生成器必须稳定唯一，避免使用 index
3. **大列表优化**：使用 LazyForEach 替代 ForEach 处理长列表
4. **条件 vs 可见性**：频繁切换用 `visibility` 而非条件渲染（避免重复创建销毁）
5. **样式复用**：使用 @Styles 和 @Extend 复用样式定义

```typescript
// @Extend 扩展组件样式
@Extend(Text) function titleStyle() {
  .fontSize(20)
  .fontWeight(FontWeight.Bold)
  .fontColor('#333333')
}

// @Styles 定义通用样式
@Styles function cardStyle() {
  .padding(16)
  .backgroundColor(Color.White)
  .borderRadius(8)
  .shadow({ radius: 4, color: '#10000000' })
}
```

---

> 参考：HarmonyOS 开发者文档, ArkUI 开发指南, ArkTS 语言规范
