using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;

namespace AOC_2026.Day02;

enum Color { Red, Orange, Yellow, Green, Blue, Violet }

static class Program
{
    static void Main()
    {
        // 1) Tests sur les exemples de l'énoncé
        var tests1 = new (string prog, int exp)[] {
            ("obbvb", 16), ("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35) };
        var tests2 = new (string prog, int exp)[] {
            ("rybryb", 32), ("vrvbvg", 33), ("groovyyoyo", 55), ("roygbvroygbvroygbv", 103) };

        foreach (var (prog, exp) in tests1) Check($"P1 {prog}", Part1(ParseProgram(prog)), exp);
        foreach (var (prog, exp) in tests1) Check($"P1 LINQ {prog}", Part1Linq(ParseProgram(prog)), exp);
        foreach (var (prog, exp) in tests2) Check($"P2 {prog}", Part2(ParseProgram(prog)), exp);

        // 2) Vrai input
        var program = ParseProgram(File.ReadAllText("E:/GitHub/Advent-of-code/AOC-2026/C#/Day02/input.txt"));
        Console.WriteLine($"Partie 1 : {Part1(program)}");
        Console.WriteLine($"Partie 2 : {Part2(program)}");
    }

    static void Check(string name, int actual, int expected) =>
        Console.WriteLine($"{(actual == expected ? "OK " : "ERR")} {name} = {actual} (attendu {expected})");

    static Color Parse(char c) => c switch
    {
        'r' => Color.Red,
        'o' => Color.Orange,
        'y' => Color.Yellow,
        'g' => Color.Green,
        'b' => Color.Blue,
        'v' => Color.Violet,
        _ => throw new ArgumentException($"Invalid color character: {c}")
    };

    static Color[] ParseProgram(string text) =>
        text.Trim().Select(Parse).ToArray();

    static int Distance(Color from, Color to) =>
        ((int)to - (int)from + 5) % 6 + 1;

    static int Part1(Color[] program)
    {
        Color position = Color.Red;
        int total = 0;
        foreach (Color next in program)
        {
            total += Distance(position, next);
            position = next;
        }
        return total;
    }

    static int Part1Linq(Color[] program) =>
        program.Aggregate((pos: Color.Red, total: 0),
            (acc, next) => (next, acc.total + Distance(acc.pos, next))).total;

    static int[] CountColors(Color[] program)
    {
        int[] counts = new int[6];
        foreach (Color c in program) counts[(int)c]++;
        return counts;
    }

    static int Part2(Color[] program)
    {
        int[] counts = CountColors(program);
        Color position = Color.Red;
        int total = 0;

        for (int step = 0; step < program.Length; step++)
        {
            for (int d = 6; d >= 1; d--)
            {
                var candidate = (Color)(((int)position + d) % 6);
                if (counts[(int)candidate] > 0)
                {
                    counts[(int)candidate]--;
                    total += d;
                    position = candidate;
                    break;
                }
            }
        }
        return total;
    }
}