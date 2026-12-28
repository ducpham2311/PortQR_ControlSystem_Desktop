using System.Net.Http;
using System.Net.Http.Json;
using System.Text.Json.Serialization;

namespace PortControl.WPF.Core;

public sealed class ApiService
{
    private readonly HttpClient _http = new() { BaseAddress = new Uri("http://127.0.0.1:8000/") };
    public async Task<string> HealthAsync()
    {
        var data = await _http.GetFromJsonAsync<HealthDto>("health");
        return data?.status ?? "unknown";
    }
    public async Task<List<VesselDto>> GetVesselsAsync() =>
        await _http.GetFromJsonAsync<List<VesselDto>>("api/vessels") ?? [];
    public async Task CreateVesselAsync(VesselInput data)
    {
        var response = await _http.PostAsJsonAsync("api/vessels", data);
        response.EnsureSuccessStatusCode();
    }
    public async Task UpdateVesselAsync(int id, VesselInput data)
    {
        var response = await _http.PutAsJsonAsync($"api/vessels/{id}", data);
        response.EnsureSuccessStatusCode();
    }
    public async Task DeleteVesselAsync(int id)
    {
        var response = await _http.DeleteAsync($"api/vessels/{id}");
        response.EnsureSuccessStatusCode();
    }
}
public sealed class HealthDto { public string status { get; set; } = ""; }
public sealed class VesselDto
{
    [JsonPropertyName("id")] public int Id { get; set; }
    [JsonPropertyName("registration_no")] public string RegistrationNo { get; set; } = "";
    [JsonPropertyName("vessel_name")] public string VesselName { get; set; } = "";
    [JsonPropertyName("owner_name")] public string OwnerName { get; set; } = "";
    [JsonPropertyName("station_id")] public int? StationId { get; set; }
    [JsonPropertyName("qr_code")] public string QrCode { get; set; } = "";
}
public sealed class VesselInput
{
    [JsonPropertyName("registration_no")] public string RegistrationNo { get; set; } = "";
    [JsonPropertyName("vessel_name")] public string VesselName { get; set; } = "";
    [JsonPropertyName("owner_name")] public string OwnerName { get; set; } = "";
    [JsonPropertyName("station_id")] public int? StationId { get; set; }
}
