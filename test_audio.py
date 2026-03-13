from services.audio_verifier import verify_audio_visual_complaint

print(
    verify_audio_visual_complaint(
        "test.mp4",
        "noise pollution"
    )
)