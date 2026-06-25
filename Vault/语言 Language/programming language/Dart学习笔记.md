---
id: note-20260503-dwdj
title: Dart学习笔记
type: note
tags:
  - programming
  - dart
  - language
concepts:
  - Dart
  - Flutter
  - 变量
  - 函数
  - 面向对象
related: []
source: user
created_at: '20260503'
updated_at: '20260503'
confidence: 1.0
summary: ''
---

# Dart 学习笔记

## 一、Dart 简介

Dart 是 Google 开发的面向对象编程语言，用于构建移动、桌面、Web 和后端应用。它是 Flutter 框架的底层语言，强调高性能和开发者体验。

**核心特性**：
- 静态类型 + 类型推断，AOT 和 JIT 双编译模式
- 健全的空安全 (Sound Null Safety)
- 原生支持异步编程 (async/await, Future, Stream)
- 一切皆对象（包括基本类型），无原始类型

```dart
void main() {
  print('Hello Dart!');
}
```

## 二、Hello World

```dart
// 入口函数
void main() {
  print('Hello, World!');

  // 箭头函数简写
  var greet = (String name) => 'Hello, $name!';
  print(greet('Dart'));
}
```

运行：`dart run hello.dart`

## 三、变量与类型系统

### 3.1 变量声明

```dart
// 类型推断
var name = 'Dart';        // String
var year = 2025;          // int
var pi = 3.14159;         // double
var list = [1, 2, 3];    // List<int>

// 显式类型
String text = 'Hello';
int count = 42;
bool isValid = true;

// final 和 const
final now = DateTime.now();   // 运行时确定，只能赋值一次
const PI = 3.14159;           // 编译时常量
```

### 3.2 基本类型

```dart
// 数字
int a = 10;
double b = 3.14;
num c = 42;   // int 或 double 的父类

// 字符串
String s1 = '单引号';
String s2 = "双引号";
String multi = '''
多行
字符串
''';

// 字符串插值
String name = 'Dart';
print('Hello, $name!');
print('1 + 1 = ${1 + 1}');

// 布尔
bool flag = true;

// 空安全：非空类型不能为 null
String? nullable = null;    // 可空类型
String nonNull = 'value';   // 非空类型
```

### 3.3 dynamic 与 Object

```dart
dynamic x = 'hello';  // 跳过类型检查
x = 42;               // 允许

Object y = 'hello';   // 所有类型的父类
// y.length;          // 编译错误，Object 没有 length
```

## 四、集合类型

```dart
// List
var list = [1, 2, 3];
List<String> names = ['Alice', 'Bob'];
list.add(4);
list.removeAt(0);

// Set
var set = {1, 2, 3, 3};  // {1, 2, 3}
Set<String> tags = {'dart', 'flutter'};

// Map
var map = {'key': 'value', 'count': 42};
Map<String, dynamic> json = {
  'name': 'Dart',
  'version': 3.0,
};

// 展开运算符
var combined = [...list, 4, 5, ...set];

// 集合 if/for
var nav = ['Home', if (isLoggedIn) 'Profile'];
var squares = [for (var i = 0; i < 5; i++) i * i];
```

## 五、流程控制

```dart
// if/else
if (score >= 90) {
  grade = 'A';
} else if (score >= 80) {
  grade = 'B';
} else {
  grade = 'C';
}

// switch (支持模式匹配 Dart 3.0+)
switch (obj) {
  case int value when value > 0:
    print('positive int');
  case String _:
    print('string');
  default:
    print('other');
}

// for 循环
for (var i = 0; i < 10; i++) { ... }
for (final item in list) { ... }
while (condition) { ... }
do { ... } while (condition);
```

## 六、函数

### 6.1 函数基础

```dart
// 标准定义
int add(int a, int b) {
  return a + b;
}

// 箭头函数（单表达式）
int multiply(int a, int b) => a * b;

// 可选位置参数
String greet(String name, [String title = 'Mr.']) {
  return 'Hello, $title $name';
}
print(greet('Smith'));
print(greet('Smith', 'Dr.'));

// 命名参数
void configure({required String host, int port = 8080, bool ssl = false}) {
  print('$host:$port ssl=$ssl');
}
configure(host: 'localhost', port: 3000);
```

### 6.2 函数作为一等公民

```dart
// 匿名函数
var callback = (int x) => x * 2;

// 高阶函数
List<int> apply(List<int> items, int Function(int) fn) {
  return items.map(fn).toList();
}

// 闭包
Function makeCounter() {
  int count = 0;
  return () => ++count;
}
final counter = makeCounter();
print(counter());  // 1
print(counter());  // 2
```

## 七、注释

```dart
// 单行注释

/*
 * 多行注释
 */

/// 文档注释（用于 API 文档生成）
/// ```dart
/// var result = add(1, 2);
/// ```
int add(int a, int b) => a + b;
```

## 八、导入 (Import)

```dart
// 内置库
import 'dart:math';
import 'dart:convert';
import 'dart:io';

// 第三方包（pubspec.yaml 声明依赖）
import 'package:http/http.dart' as http;

// 相对路径
import '../utils/helper.dart';

// 别名
import 'package:lib/lib.dart' as lib;

// 只导入部分
import 'package:lib/lib.dart' show FuncA, ClassB;
// 排除部分
import 'package:lib/lib.dart' hide InternalClass;

// 延迟加载
import 'package:heavy/lib.dart' deferred as heavy;
// 使用时: await heavy.loadLibrary();
```

## 九、类 (Class)

### 9.1 类定义与构造

```dart
class Point {
  // 实例变量
  final double x;
  final double y;

  // 构造方法
  Point(this.x, this.y);

  // 命名构造
  Point.origin()
      : x = 0,
        y = 0;

  // 初始化列表
  Point.fromMap(Map<String, double> map)
      : x = map['x']!,
        y = map['y']!;

  // 实例方法
  double distanceTo(Point other) {
    var dx = x - other.x;
    var dy = y - other.y;
    return sqrt(dx * dx + dy * dy);
  }

  // getter
  double get magnitude => sqrt(x * x + y * y);

  // setter
  set scale(double factor) {
    // 不能改 final 字段，这里仅演示
  }

  // 运算符重载
  Point operator +(Point other) => Point(x + other.x, y + other.y);

  @override
  String toString() => 'Point($x, $y)';
}
```

### 9.2 继承

```dart
class Animal {
  final String name;
  Animal(this.name);

  void speak() => print('$name makes a sound');
}

class Dog extends Animal {
  final String breed;

  // 调用父类构造
  Dog(String name, this.breed) : super(name);

  @override
  void speak() => print('$name barks!');
}
```

### 9.3 抽象类与接口

```dart
// 抽象类
abstract class Shape {
  double get area;     // 抽象 getter
  double perimeter();  // 抽象方法
}

class Circle extends Shape {
  final double radius;
  Circle(this.radius);

  @override
  double get area => pi * radius * radius;

  @override
  double perimeter() => 2 * pi * radius;
}

// Dart 没有 interface 关键字，任何类都可作为接口
// 用 implements
class Printable {
  void printContent() => print('content');
}

class Document implements Printable {
  @override
  void printContent() => print('Document content');
}
```

### 9.4 Mixin

```dart
mixin Flyable {
  void fly() => print('Flying...');
}

mixin Swimable {
  void swim() => print('Swimming...');
}

class Duck extends Animal with Flyable, Swimable {
  Duck(super.name);
}

final duck = Duck('Donald');
duck.speak();  // Animal
duck.fly();    // Flyable
duck.swim();   // Swimable
```

### 9.5 扩展方法

```dart
extension StringExtension on String {
  String capitalize() =>
      isEmpty ? this : '${this[0].toUpperCase()}${substring(1)}';

  bool get isPalindrome => split('').reversed.join() == this;
}

print('hello'.capitalize());   // Hello
print('radar'.isPalindrome);   // true
```

## 十、空安全 (Null Safety)

```dart
// 非空类型（默认）
String name = 'Dart';
// name = null;  // 编译错误

// 可空类型
String? nullableName;
nullableName = null;   // 允许

// 空值检查与智能提升
int? maybeInt;
if (maybeInt != null) {
  print(maybeInt + 1);  // 自动提升为 int
}

// 安全调用
int? length = nullableName?.length;

// 空值合并 ??
String display = nullableName ?? 'Guest';

// 空断言 !（谨慎使用）
String definitely = nullableName!;  // 若为 null 抛运行时异常

// late 延迟初始化
late final String lazyValue;
lazyValue = 'initialized later';
```

## 十一、异步编程

### 11.1 Future

```dart
// 返回 Future 的函数
Future<String> fetchData() async {
  await Future.delayed(Duration(seconds: 2));
  return 'Data loaded';
}

// 使用
void load() async {
  print('Loading...');
  String data = await fetchData();
  print(data);
}

// then/catch
fetchData()
    .then((data) => print(data))
    .catchError((err) => print('Error: $err'))
    .whenComplete(() => print('Done'));

// Future 工具
Future.wait([fetchData(), fetchData()]);     // 等待全部
Future.any([fetchData(), fetchData()]);      // 取最快
```

### 11.2 Stream

```dart
// 创建 Stream
Stream<int> countStream(int max) async* {
  for (int i = 1; i <= max; i++) {
    await Future.delayed(Duration(seconds: 1));
    yield i;
  }
}

// 监听
void listen() async {
  await for (final value in countStream(5)) {
    print(value);
  }
}

// Stream 操作符
countStream(10)
    .where((n) => n % 2 == 0)
    .map((n) => n * 2)
    .listen(print);

// StreamController
final controller = StreamController<String>();
controller.stream.listen(print);
controller.add('event');
controller.close();
```

## 十二、错误处理

```dart
try {
  var result = await riskyOperation();
} on FormatException catch (e) {
  print('Format error: $e');
} on IOException {
  print('IO failed');
} catch (e, stackTrace) {
  print('Unexpected: $e');
  print(stackTrace);
} finally {
  print('Cleanup');
}

// 抛出异常
throw Exception('Something went wrong');
throw FormatException('Invalid format');
```

## 十三、泛型

```dart
// 泛型类
class Box<T> {
  T value;
  Box(this.value);
}

var intBox = Box<int>(42);
var strBox = Box<String>('hello');

// 泛型函数
T first<T>(List<T> items) => items[0];

// 泛型约束
class NumberBox<T extends num> {
  T value;
  NumberBox(this.value);
  double half() => value / 2;
}
```

## 十四、枚举

```dart
enum Status { pending, approved, rejected }

// 增强枚举 (Dart 2.17+)
enum Color {
  red(0xFF0000),
  green(0x00FF00),
  blue(0x0000FF);

  final int hexValue;
  const Color(this.hexValue);
}
```

## 十五、包管理与 pubspec

```yaml
# pubspec.yaml
name: my_project
description: A Dart project
version: 1.0.0
environment:
  sdk: '>=3.0.0 <4.0.0'
dependencies:
  http: ^1.1.0
  path: ^1.8.0
dev_dependencies:
  test: ^1.24.0
  lints: ^3.0.0
```

```bash
dart pub get       # 获取依赖
dart pub upgrade   # 升级依赖
dart pub add http  # 添加依赖
```

## 十六、常用 dart:* 库

| 库 | 功能 |
|:---|:---|
| `dart:core` | 核心类型(自动导入) |
| `dart:async` | Future, Stream, Completer |
| `dart:convert` | JSON, Base64, UTF-8 |
| `dart:io` | 文件、网络、进程 |
| `dart:math` | 数学函数、随机数 |
| `dart:collection` | HashMap, LinkedList, Queue |

---

> 参考：dart.dev 官方文档, Dart Language Tour, Effective Dart
