[English](../README.md) | [Tiếng Việt](./README.vi.md)

# Rozumari (ローズマリー) — Hộp thuốc hổ trợ người già và bệnh nhân

<p align="center">
  <a href="https://github.com/yuurei-labs/rozumari/releases?q=%22%40rozumari%2Fapi%22&expanded=true">
    <img src="https://img.shields.io/github/package-json/v/yuurei-labs/rozumari?filename=apps%2Fapi%2Fpackage.json&label=%40rozumari%2Fapi" alt="Phiên bản API">
  </a>
  <a href="https://github.com/yuurei-labs/rozumari/releases?q=%22%40rozumari%2Fweb%22&expanded=true">
    <img src="https://img.shields.io/github/package-json/v/yuurei-labs/rozumari?filename=apps%2Fweb%2Fpackage.json&label=%40rozumari%2Fweb" alt="Phiên bản Web">
  </a>
  <a href="https://github.com/yuurei-labs/rozumari/releases?q=%22%40rozumari%2Fmobile%22&expanded=true">
    <img src="https://img.shields.io/github/package-json/v/yuurei-labs/rozumari?filename=apps%2Fmobile%2Fpackage.json&label=%40rozumari%2Fmobile" alt="Phiên bản Mobile">
  </a>
  <a href="https://github.com/yuurei-labs/rozumari/releases?q=%22%40rozumari%2Ffirmware%22&expanded=true">
    <img src="https://img.shields.io/github/package-json/v/yuurei-labs/rozumari?filename=packages%2Ffirmware%2Fpackage.json&label=%40rozumari%2Ffirmware" alt="Phiên bản Firmware">
  </a>
  <a href="../LICENSE">
    <img src="https://img.shields.io/github/license/yuurei-labs/rozumari" alt="Giấy phép">
  </a>
</p>

**Rozumari** là hệ thống hộp thuốc thông minh ứng dụng IoT, được phát triển nhằm hỗ trợ người cao tuổi và bệnh nhân thực hiện lịch uống thuốc. Hệ thống kết hợp thiết bị nhả thuốc tự động, firmware nhúng, máy chủ backend, ứng dụng web và ứng dụng di động để hỗ trợ người dùng tuân thủ lịch dùng thuốc, đồng thời giúp người chăm sóc theo dõi trạng thái thiết bị và kết quả nhả thuốc.

## Video demo

[![Video demo hệ thống Rozumari](https://img.youtube.com/vi/syscZir9Iwc/hqdefault.jpg)](https://youtu.be/syscZir9Iwc?si=fBr9QWwq3Cb5etOe)

## Thông tin đề tài

- **Tên đề tài:** Hộp thuốc hổ trợ người già và bệnh nhân
- **Mã học phần:** 422001423801
- **Giảng viên hướng dẫn:** ThS. Trần Hồng Vinh

### Thành viên thực hiện

| MSSV     | Họ và tên   | Phụ trách |
| -------- | ----------- | --------- |
| 22653991 | Trần Tiên   | Phần mềm  |
| 22637811 | Đào Anh Huy | Phần cứng |

## Các chức năng chính

### 1. Quản lý lịch uống thuốc

- Tạo lịch uống thuốc theo khoảng ngày, các ngày trong tuần và thời điểm cụ thể.
- Cấu hình một hoặc nhiều loại thuốc trong mỗi khung lịch, kèm số lượng cần nhả.
- Hỗ trợ phân loại thuốc bắt buộc và thuốc tùy chọn trong một lần nhả.
- Xem, cập nhật lịch và truy xuất các lịch cần thực hiện trong ngày.
- Kiểm tra dữ liệu lịch, số lượng thuốc và trạng thái trước khi thực hiện nhả thuốc.

### 2. Nhả thuốc tự động và theo dõi trạng thái

- Firmware điều khiển cơ cấu động cơ để đưa thuốc từ ngăn chứa đến khay nhận theo lịch.
- Cảm biến hồng ngoại (IR) phát hiện thuốc đi qua đường nhả và kiểm tra khu vực nhận thuốc.
- Đối chiếu số lượng phát hiện được với số lượng đã cấu hình để xác định kết quả nhả.
- Cơ cấu ngăn kéo và còi buzzer hỗ trợ thông báo khi thuốc đã sẵn sàng để người dùng lấy.
- Màn hình LCD hiển thị thông tin thiết bị, lịch uống thuốc và thông báo trạng thái.
- Kết quả thực hiện được đồng bộ về backend để cập nhật tiến trình lịch.

**Lưu ý:** Hệ thống theo dõi tín hiệu nhả thuốc và một số thao tác nhận thuốc, nhưng không thể xác nhận người dùng đã thực sự nuốt thuốc.

### 3. Quản lý thiết bị và cấu hình

- Quản trị viên có thể khởi tạo và quản lý thiết bị trên hệ thống.
- Liên kết hoặc hủy liên kết thiết bị với tài khoản người dùng thông qua quy trình liên kết và mã QR.
- Cấu hình Wi-Fi và các thông số thiết bị qua Bluetooth Low Energy (BLE).
- Quản lý các ngăn chứa, tên ngăn và số lượng thuốc.
- Hỗ trợ thay thế, thêm hoặc trừ số lượng tồn kho.
- Khi một lần nhả thuốc được ghi nhận thành công, số lượng tương ứng trong ngăn chứa có thể được cập nhật giảm.

### 4. Ứng dụng web và di động

**Web Dashboard**

- Quản lý tài khoản người dùng và thiết bị.
- Theo dõi lịch uống thuốc, trạng thái thực hiện và thông tin tồn kho.
- Quản lý ngăn chứa và thao tác nhả thuốc theo các chức năng được hỗ trợ.
- Cung cấp giao diện quản trị người dùng và thiết bị.

**Mobile Application**

- Theo dõi tổng quan thiết bị và lịch uống thuốc.
- Xem trạng thái lịch và thông tin liên quan đến việc nhả thuốc.
- Xem danh sách thông báo, phân nhóm theo thời gian và số lượng thông báo chưa đọc.
- Quản lý thông tin tài khoản và các tài khoản OAuth được liên kết.

### 5. Thông báo và đồng bộ thời gian thực

- Lưu thông báo từ thiết bị và hệ thống theo các mức thông tin, cảnh báo và lỗi.
- Cung cấp lịch sử thông báo trên ứng dụng.
- Sử dụng WebSocket làm cơ chế giao tiếp thời gian thực thống nhất giữa các thành phần của hệ thống.
- Đồng bộ thông tin thiết bị và lịch uống thuốc giữa backend và firmware.

## Kiến trúc hệ thống

Rozumari được chia thành bốn thành phần chính:

1. **Thiết bị nhúng:** Firmware trên vi điều khiển điều khiển màn hình, cơ cấu động cơ nhả thuốc, còi buzzer, nút nhấn và các cảm biến hồng ngoại.
2. **Backend:** Dịch vụ Bun và TypeScript sử dụng Effect, cung cấp xác thực, quản lý người dùng, thiết bị, lịch uống thuốc, tồn kho, thông báo và giao tiếp thời gian thực. Dữ liệu được lưu trữ bằng PostgreSQL thông qua Drizzle ORM.
3. **Ứng dụng người dùng:** Web Dashboard xây dựng bằng React và ứng dụng di động React Native/Expo phục vụ quản lý, theo dõi hệ thống.
4. **Các gói dùng chung:** API contract, thư viện tiện ích và UI components dùng chung giữa các ứng dụng.

## Công nghệ sử dụng

| Thành phần | Công nghệ |
| --- | --- |
| Backend | Bun, TypeScript, Effect, Effect HTTP API |
| Cơ sở dữ liệu | PostgreSQL, Drizzle ORM |
| Web | React, React Router |
| Mobile | React Native, Expo Router |
| Firmware | MicroPython, màn hình ST7735, BLE, điều khiển động cơ và cảm biến |
| Giao tiếp thời gian thực | WebSocket |
| Quản lý monorepo | Bun workspaces, Turborepo |
| Thiết kế phần cứng và danh sách linh kiện | Các tệp thiết kế EDA, [danh sách linh kiện](./bom.pdf) |

## Cấu trúc dự án

```text
.
├── apps/
│   ├── api/        # Backend API và dịch vụ thời gian thực
│   ├── mobile/     # Ứng dụng di động
│   └── web/        # Web Dashboard
├── packages/
│   ├── contract/   # API contract và schema dùng chung
│   ├── eda/        # Tệp thiết kế mạch điện tử
│   ├── firmware/   # Firmware MicroPython cho thiết bị
│   ├── lib/        # Thư viện tiện ích dùng chung
│   └── ui/         # UI components dùng chung
├── docs/           # Tài liệu dự án
├── LICENSE
└── README.md
```

## Phạm vi và giới hạn hiện tại

- Kết quả nhả thuốc được xác định dựa trên cảm biến và tín hiệu tương tác của thiết bị; đây không phải bằng chứng xác nhận người dùng đã uống hoặc nuốt thuốc.
- Hệ thống hiện có chức năng lưu và hiển thị thông báo trong ứng dụng. Không nên hiểu điều này là xác nhận rằng hạ tầng push notification hoặc email cảnh báo cho người chăm sóc đã được cấu hình đầy đủ.

## Hướng phát triển

Một số hướng có thể tiếp tục nghiên cứu và phát triển:

- **Kiểm kê thuốc tự động:** Nghiên cứu cảm biến trọng lượng hoặc xử lý ảnh để ước lượng số lượng thuốc còn lại trong từng ngăn.
- **Nhận diện thuốc:** Nghiên cứu camera và xử lý ảnh để phân biệt thuốc với các vật thể khác.
- **Tương tác bằng giọng nói:** Bổ sung hướng dẫn và điều khiển bằng giọng nói để hỗ trợ người dùng gặp khó khăn khi thao tác.
- **Quản lý nhiều bệnh nhân:** Mở rộng mô hình thiết bị và lịch để phục vụ nhiều hồ sơ bệnh nhân.
- **Phân tích mức độ tuân thủ:** Tổng hợp dữ liệu lịch sử để hỗ trợ người chăm sóc nhận biết các xu hướng bỏ lỡ lịch.

Đây là các định hướng tương lai, không phải những chức năng đã được xác nhận là hoàn thiện trong phiên bản hiện tại.

## Giấy phép

Dự án được phát hành theo giấy phép Apache License 2.0. Xem tệp [LICENSE](../LICENSE) để biết thêm chi tiết.
