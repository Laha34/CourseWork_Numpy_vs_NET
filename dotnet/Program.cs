using BenchmarkDotNet.Running;
using BenchmarkDotNet.Configs;
using BenchmarkDotNet.Reports;
using BenchmarkDotNet.Loggers;
using BenchmarkDotNet.Exporters.Json;
using NumpyNetBenchmark.Benchmarks;
using System.Text.Json;
using System.IO;
using System.Collections.Generic;

class Program
{
    static void Main(string[] args)
    {
        var config = DefaultConfig.Instance
            .WithOptions(BenchmarkDotNet.Configs.ConfigOptions.DisableOptimizationsValidator);

        var summary = BenchmarkRunner.Run<MathBenchmarks>(config);

        var results = new List<Dictionary<string, object>>();

        foreach (var report in summary.Reports)
        {
            var benchStats = new Dictionary<string, object>();
            benchStats["Method"] = report.BenchmarkCase.Descriptor.WorkloadMethod.Name;

            var stats = report.ResultStatistics;

            if (stats != null)
            {
                var statDict = new Dictionary<string, object>
                {
                    ["Mean"] = stats.Mean,
                    ["StdDev"] = stats.StandardDeviation,
                    ["Variance"] = stats.Variance,
                    ["Min"] = stats.Min,
                    ["Max"] = stats.Max,
                    ["Median"] = stats.Median,
                };

                benchStats["Statistics"] = statDict;
            }

            results.Add(benchStats);
        }

        // створюємо папку results якщо її немає
        Directory.CreateDirectory("results");
        File.WriteAllText("results/results.json", JsonSerializer.Serialize(results, new JsonSerializerOptions { WriteIndented = true }));
    }
}
