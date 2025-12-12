using BenchmarkDotNet.Attributes;
using NumpyDotNet; // <- обов'язково

namespace NumpyNetBenchmark.Benchmarks
{
    [MemoryDiagnoser]
    public class MathBenchmarks
    {
        private ndarray a; // <- замість NDarray
        private ndarray b;

        [GlobalSetup]
        public void Setup()
        {
            int N = 10_000_000;

            // Для тесту поки використовуємо arange
            a = np.arange(0, N);
            b = np.arange(0, N);
        }

        [Benchmark] public void Add()       => np.add(a, b);
        [Benchmark] public void Multiply()  => np.multiply(a, b);
        [Benchmark] public void Sqrt()      => np.sqrt(a);
        [Benchmark] public void Dot()       => np.dot(a, b);
        [Benchmark] public void Sin()       => np.sin(a);
        [Benchmark] public void Cos()       => np.cos(a);
        [Benchmark] public void Exp()       => np.exp(a);
        [Benchmark] public void Log()       => np.log(a);
        [Benchmark] public void Sum()       => np.sum(a);
        [Benchmark] public void Mean()      => np.mean(a);
        [Benchmark] public void Std()       => np.std(a);
        [Benchmark] public void Var()       => np.var(a);
        [Benchmark] public void Max()       => np.max(a);
        [Benchmark] public void Min()       => np.min(a);
        [Benchmark] public void Sort()      => np.sort(a);
    }
}
