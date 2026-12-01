

// string[] lignes = File.ReadAllLines("E:/GitHub/Advent-of-code/AOC-2026/day-01/C#/Day01/input.txt");
using System.Runtime.Versioning;

/** lire le fichier **/
string[] lignes = File.ReadAllLines("E:/GitHub/Advent-of-code/AOC-2026/day-01/C#/Day01/test.txt");
int[] ids = lignes.Select(int.Parse).ToArray();
// Console.WriteLine($"{ids.Length} IDs lus");

/** compter avec un dictionnaire **/

var compteur = new Dictionary<int, int>();
foreach (var id in ids)
{
    compteur[id] = compteur.GetValueOrDefault(id)+1;
}

// Console.Write(compteur[57]);

/** les 3 plus fréquents (partie 1) **/

long partie1 = compteur
    .OrderByDescending(kv => kv.Value)
    .Take(3)
    .Select(kv => (long)kv.Key)
    .Aggregate(1L, (produit, x) => produit * x);

Console.Write($"Test : \n\tPartie 1 : {partie1}");

/** les 3 moins fréquents (partie 2) **/

long partie2 = compteur
    .OrderBy(kv => kv.Value)
    .Take(3).Select(kv => (long)kv.Key)
    .Aggregate(1L, (p, x) => p*x);

Console.Write($"\n\tPartie 2 : {partie2}");


/** refactoriser en méthodes **/

static Dictionary<int, int> Compter(IEnumerable<int> ids) =>
    ids.GroupBy(i => i).ToDictionary(g => g.Key, g => g.Count());

static long ProduitDesTrois(IEnumerable<KeyValuePair<int, int>> triés) =>
    triés.Take(3).Aggregate(1L, (p, kv) => p * kv.Key);

var compteurs = Compter(File.ReadLines("E:/GitHub/Advent-of-code/AOC-2026/day-01/C#/Day01/input.txt").Select(int.Parse));
Console.WriteLine($"\n\nInput : \n\tPartie 1 : {ProduitDesTrois(compteurs.OrderByDescending(kv => kv.Value))}");
Console.WriteLine($"\n\tPartie 2 : {ProduitDesTrois(compteurs.OrderBy(kv => kv.Value))}");


