plugins {
    id("com.android.application")
}

// Varian aplikasi: skd (lengkap), twk, tiu, tkp. Pilih dengan: gradle assembleDebug -PskdVariant=twk
val skdVariant = ((project.findProperty("skdVariant") as String?) ?: "skd").lowercase()
val variantNames = mapOf("skd" to "Latihan SKD", "twk" to "Latihan TWK", "tiu" to "Latihan TIU", "tkp" to "Latihan TKP")
require(skdVariant in variantNames) { "skdVariant harus salah satu dari ${variantNames.keys}" }

android {
    namespace = "id.latihanskd.app"
    compileSdk = 34

    defaultConfig {
        applicationId = if (skdVariant == "skd") "id.latihanskd.app" else "id.latihanskd.$skdVariant"
        resValue("string", "app_name", variantNames.getValue(skdVariant))
        minSdk = 26
        targetSdk = 34
        versionCode = (System.getenv("GITHUB_RUN_NUMBER") ?: "1").toInt()
        versionName = "1." + (System.getenv("GITHUB_RUN_NUMBER") ?: "0")
    }

    buildTypes {
        release {
            isMinifyEnabled = false
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
}

dependencies {
    implementation("androidx.webkit:webkit:1.11.0")
}
