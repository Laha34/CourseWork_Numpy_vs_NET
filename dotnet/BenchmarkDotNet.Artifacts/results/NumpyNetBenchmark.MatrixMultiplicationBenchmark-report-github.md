```

BenchmarkDotNet v0.13.12, Windows 11 (10.0.26100.6899)
AMD Ryzen 5 4500U with Radeon Graphics, 1 CPU, 6 logical and 6 physical cores
.NET SDK 8.0.121
  [Host]     : .NET 8.0.21 (8.0.2125.47513), X86 RyuJIT AVX2
  DefaultJob : .NET 8.0.21 (8.0.2125.47513), X86 RyuJIT AVX2


```
| Method           | Mean       | Error    | StdDev   |
|----------------- |-----------:|---------:|---------:|
| MultiplyDotNet   |   352.8 ms |  7.05 ms | 11.98 ms |
| MultiplyNumSharp | 5,220.5 ms | 40.91 ms | 34.16 ms |
