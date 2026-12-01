// 由 tools/gen_xaml.py 从 tokens/easing.json 生成，勿手改。
namespace Kanesumi.Xaml.Motion
{
    /// <summary>Kanesumi cubic-bezier 曲线（x1, y1, x2, y2）。</summary>
    public static class KanesumiEasingTokens
    {
        public static readonly float[] UwpOpen = { 0.1f, 0.9f, 0.2f, 1.0f };
        public static readonly float[] UwpClose = { 0.7f, 0.0f, 1.0f, 0.5f };
        public static readonly float[] EaseOutCubic = { 0.33f, 1.0f, 0.68f, 1.0f };
        public static readonly float[] MetroDefault = { 0.333333f, 0.666667f, 0.666667f, 1.0f };
        public static readonly float[] MetroCubic = { 0.333333f, 1.0f, 0.666667f, 1.0f };
        public static readonly float[] Standard = { 0.2f, 0.0f, 0.0f, 1.0f };
        public static readonly float[] Linear = { 0.0f, 0.0f, 1.0f, 1.0f };
    }
}
