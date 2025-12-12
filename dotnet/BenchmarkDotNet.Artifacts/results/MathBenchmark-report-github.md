```

BenchmarkDotNet v0.13.12, Windows 11 (10.0.26100.6899)
AMD Ryzen 5 4500U with Radeon Graphics, 1 CPU, 6 logical and 6 physical cores
.NET SDK 8.0.121
  [Host]     : .NET 8.0.21 (8.0.2125.47513), X86 RyuJIT AVX2
  DefaultJob : .NET 8.0.21 (8.0.2125.47513), X86 RyuJIT AVX2


```
| Method                       | Mean       | Error    | StdDev   |
|----------------------------- |-----------:|---------:|---------:|
| DotNetMatrixMultiplication   |   559.9 ms | 11.48 ms | 32.94 ms |
| NumSharpMatrixMultiplication | 5,063.6 ms | 36.77 ms | 30.70 ms |
