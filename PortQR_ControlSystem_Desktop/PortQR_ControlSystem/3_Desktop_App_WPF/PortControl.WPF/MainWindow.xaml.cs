using System.Windows;
using PortControl.WPF.Core;

namespace PortControl.WPF;

public partial class MainWindow : Window
{
    private readonly ApiService _api = new();
    public MainWindow()
    {
        InitializeComponent();
        Loaded += async (_, _) => await RefreshAsync();
    }
    private async Task RefreshAsync()
    {
        try
        {
            var status = await _api.HealthAsync();
            var vessels = await _api.GetVesselsAsync();
            VesselGrid.ItemsSource = vessels;
            StatusText.Text = $"Backend: {status} | Tổng số tàu: {vessels.Count} | API localhost:8000";
        }
        catch (Exception ex) { StatusText.Text = "Không kết nối được Backend: " + ex.Message; }
    }
    private async void Refresh_Click(object sender, RoutedEventArgs e) => await RefreshAsync();
    private async void Add_Click(object sender, RoutedEventArgs e)
    {
        var reg = Microsoft.VisualBasic.Interaction.InputBox("Số đăng ký tàu:", "Thêm tàu");
        if (string.IsNullOrWhiteSpace(reg)) return;
        var name = Microsoft.VisualBasic.Interaction.InputBox("Tên tàu:", "Thêm tàu");
        if (string.IsNullOrWhiteSpace(name)) return;
        try { await _api.CreateVesselAsync(new VesselInput { RegistrationNo=reg, VesselName=name }); await RefreshAsync(); }
        catch (Exception ex) { MessageBox.Show(ex.Message, "Lỗi"); }
    }
    private async void Edit_Click(object sender, RoutedEventArgs e)
    {
        if (VesselGrid.SelectedItem is not VesselDto v) { MessageBox.Show("Chọn một tàu."); return; }
        var reg = Microsoft.VisualBasic.Interaction.InputBox("Số đăng ký:", "Sửa tàu", v.RegistrationNo);
        if (string.IsNullOrWhiteSpace(reg)) return;
        var name = Microsoft.VisualBasic.Interaction.InputBox("Tên tàu:", "Sửa tàu", v.VesselName);
        if (string.IsNullOrWhiteSpace(name)) return;
        try { await _api.UpdateVesselAsync(v.Id, new VesselInput { RegistrationNo=reg, VesselName=name, OwnerName=v.OwnerName, StationId=v.StationId }); await RefreshAsync(); }
        catch (Exception ex) { MessageBox.Show(ex.Message, "Lỗi"); }
    }
    private async void Delete_Click(object sender, RoutedEventArgs e)
    {
        if (VesselGrid.SelectedItem is not VesselDto v) { MessageBox.Show("Chọn một tàu."); return; }
        if (MessageBox.Show($"Xóa tàu {v.VesselName}?", "Xác nhận", MessageBoxButton.YesNo) != MessageBoxResult.Yes) return;
        try { await _api.DeleteVesselAsync(v.Id); await RefreshAsync(); }
        catch (Exception ex) { MessageBox.Show(ex.Message, "Lỗi"); }
    }
}
