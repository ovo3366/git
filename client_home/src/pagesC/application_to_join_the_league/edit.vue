<template>
  <view class="page_diy_edit page_application_to_join_the_league_edit" :style="{ paddingTop: vuex_custom_bar_height + 'px' }">
    <tn-nav-bar>入团申请</tn-nav-bar>
    <view class="page-custom " id="page_diy_edit" ref="scroll">
      <view class="custom-from">
        <view class="custom-from-item" v-for="(value, key) in extra_info" :key="key" v-if="extra_info">
          <view class="label">
            <text>{{ key }}</text>
          </view>
          <view class="content">
            <text>{{ value }}</text>
          </view>
        </view>
              <view v-if="$check_field('set', 'organization_name') || $check_field('add', 'organization_name') ||  $check_field('get', 'organization_name')" class="custom-from-item">
          <view class="label">
            <text>
              社团名称
            </text>
          </view>
              <!-- 文本 -->
                  <view class="content">
			<view class="input-block" v-if="(form['organization_name'] && $check_field('set','organization_name')) || (!form['organization_name'] && $check_field('add','organization_name'))">
				<input type="text" id="form_organization_name" v-model="form['organization_name']" placeholder="请输入社团名称" :disabled="disabledObj['organization_name_isDisabled']" />
							</view>
            <text v-else-if="$check_field('get','organization_name')">{{ form['organization_name'] }}</text>
          </view>
                    </view>
                    <view v-if="$check_field('set', 'club_type') || $check_field('add', 'club_type') ||  $check_field('get', 'club_type')" class="custom-from-item">
          <view class="label">
            <text>
              社团类型
            </text>
          </view>
              <!-- 文本 -->
                  <view class="content">
			<view class="input-block" v-if="(form['club_type'] && $check_field('set','club_type')) || (!form['club_type'] && $check_field('add','club_type'))">
				<input type="text" id="form_club_type" v-model="form['club_type']" placeholder="请输入社团类型" :disabled="disabledObj['club_type_isDisabled']" />
							</view>
            <text v-else-if="$check_field('get','club_type')">{{ form['club_type'] }}</text>
          </view>
                    </view>
                <view v-if="$check_field('set', 'community_users') || $check_field('add', 'community_users') ||  $check_field('get', 'community_users')" class="custom-from-item">
          <view class="label">
            <text>社团用户</text>
          </view>
          <view class="content">
            <uni-data-select
                    id="form_community_users" v-model="form['community_users']"
                    :localdata="list_user_community_users"
                    :clear="!disabledObj['community_users_isDisabled']"
                    :disabled="disabledObj['community_users_isDisabled']"
                    v-if="(form['community_users'] && $check_field('set', 'community_users')) || (!form['community_users'] && $check_field('add', 'community_users'))" style="width: 100%;">
            </uni-data-select>
            <text v-else-if="$check_field('get', 'community_users')">
              {{form['community_users']}}
            </text>
          </view>
        </view>
            <view v-if="$check_field('set', 'regular_user') || $check_field('add', 'regular_user') ||  $check_field('get', 'regular_user')" class="custom-from-item">
          <view class="label">
            <text>普通用户</text>
          </view>
          <view class="content">
            <uni-data-select
                    id="form_regular_user" v-model="form['regular_user']"
                    :localdata="list_user_regular_user"
                    :clear="!disabledObj['regular_user_isDisabled']"
                    :disabled="disabledObj['regular_user_isDisabled']"
                    v-if="(form['regular_user'] && $check_field('set', 'regular_user')) || (!form['regular_user'] && $check_field('add', 'regular_user'))" style="width: 100%;">
            </uni-data-select>
            <text v-else-if="$check_field('get', 'regular_user')">
              {{form['regular_user']}}
            </text>
          </view>
        </view>
                <view v-if="$check_field('set', 'user_name') || $check_field('add', 'user_name') ||  $check_field('get', 'user_name')" class="custom-from-item">
          <view class="label">
            <text>
              用户姓名
            </text>
          </view>
              <!-- 文本 -->
                  <view class="content">
			<view class="input-block" v-if="(form['user_name'] && $check_field('set','user_name')) || (!form['user_name'] && $check_field('add','user_name'))">
				<input type="text" id="form_user_name" v-model="form['user_name']" placeholder="请输入用户姓名" :disabled="disabledObj['user_name_isDisabled']" />
							</view>
            <text v-else-if="$check_field('get','user_name')">{{ form['user_name'] }}</text>
          </view>
                    </view>
                    <view v-if="$check_field('set', 'application_date') || $check_field('add', 'application_date') ||  $check_field('get', 'application_date')" class="custom-from-item">
          <view class="label">
            <text>
              申请日期
            </text>
          </view>
              <!-- 日期 -->
          <view class="content">
            <uni-datetime-picker :disabled="disabledObj['application_date_isDisabled']" type="date"
                     id="form_application_date" v-model="form['application_date']" placeholder="请输入申请日期"
                     v-if="(form['application_date'] && $check_field('set', 'application_date')) || (!form['application_date'] && $check_field('add', 'application_date'))" />
            <text v-else-if="$check_field('get', 'application_date')">
              {{form['application_date']}}
            </text>
          </view>
	        </view>
                    <view v-if="$check_field('set', 'application_content') || $check_field('add', 'application_content') ||  $check_field('get', 'application_content')" class="custom-from-item">
          <view class="label">
            <text>
              申请内容
            </text>
          </view>
              <!-- 多文本 -->
          <view class="content">
            <textarea id="form_application_content" v-model="form['application_content']" v-if="(form['application_content'] && $check_field('set','application_content')) || (!form['application_content'] && $check_field('add','application_content'))" :disabled="disabledObj['application_content_isDisabled']"/>
            <text v-else-if="$check_field('get','application_content')">{{ form['application_content'] }}</text>
          </view>
            </view>
              <view v-if="user_group === '管理员' || $check_examine()" class="custom-from-item">
          <view class="label">
            <text> 审核状态 </text>
          </view>
          <view class="content ">
            <uni-data-select v-model="form['examine_state']" :localdata="list_examine_state"></uni-data-select>
            <text style="margin-left: 10rpx;">
              {{ form['examine_state'] }}
            </text>
          </view>
        </view>
        <view v-if="user_group === '管理员' || $check_examine()" class="custom-from-item">
          <view class="label">
            <text>审核回复 </text>
          </view>
          <view class="content">
            <textarea v-model="form['examine_reply']"> </textarea>
          </view>
        </view>
        <view class="form-footer">
                  <view class="me-btn" @click="submitForm()">提交</view>
                </view>
      </view>
    </view>
                              </view>
</template>

<script>
import mixin from '@/libs/mixins/page.js';
							export default {
  mixins: [mixin],
    components: {
							  },
  data() {
    return {
      url_get_obj: '~/api/application_to_join_the_league/get_obj?',
      url_add: '~/api/application_to_join_the_league/add?',
      url_set: '~/api/application_to_join_the_league/set?',
	    today: new Date().toISOString().split('T')[0],
      extra_info: {},
      // 查询条件
      query: {
        application_to_join_the_league_id: 0,
          organization_name: "",
            club_type: "",
            community_users: 0,
            regular_user: 0,
            user_name: "",
            application_date: "",
            application_content: "",
        },
      obj: {
        application_to_join_the_league_id: 0,
          organization_name:  '', // 社团名称
            club_type:  '', // 社团类型
            community_users: 0, // 社团用户
            regular_user: 0, // 普通用户
            user_name:  '', // 用户姓名
            application_date: this.$toTime(new Date().getTime(), "yyyy-MM-dd"),
            application_content:  '', // 申请内容
          examine_state: "未审核",
        examine_reply: "",
      },
							      // 表单字段
      form: {
        application_to_join_the_league_id: 0,
          organization_name:  '', // 社团名称
            club_type:  '', // 社团类型
            community_users: 0, // 社团用户
            regular_user: 0, // 普通用户
            user_name:  '', // 用户姓名
            application_date: this.$toTime(new Date().getTime(), "yyyy-MM-dd"),
            application_content:  '', // 申请内容
          examine_state: "未审核",
        examine_reply: "",
      },
      disabledObj: {
          organization_name_isDisabled: false,
            club_type_isDisabled: false,
            community_users_isDisabled: false,
            regular_user_isDisabled: false,
            user_name_isDisabled: false,
            application_date_isDisabled: false,
            application_content_isDisabled: false,
        },
							                  	        	        	          // 用户列表
      list_user_community_users: [],
        	          // 用户列表
      list_user_regular_user: [],
        	        	        	          field: 'application_to_join_the_league_id',
      table_key: 'application_to_join_the_league',

      list_examine_state: [
        { value: "未审核", text: "未审核" },
        { value: "已通过", text: "已通过" },
        { value: "未通过", text: "未通过" },
      ],
							      uploadKey: '',
      uploadOptions: {
        url: this.$fullUrl('~/api/application_to_join_the_league/upload')
      },
                    payTyep: null,
							    };
  },
  computed: {
    aiForm() {
      let form = {
                                                                                                              };
      return form;
    },
														  },
  methods: {
              					submit_after(json, func) {
            const goBack = () => {
              // #ifdef H5
              if (this.$router) {
                this.$router.go(-1);
                return;
              }
              // #endif
              uni.navigateBack({ delta: 1 });
            };
						if(!this.form.application_to_join_the_league_id){
  			    					    					    					    							                                      		      					    					    									      					    					    									      					    									      					    			                              this.$toast('提交成功');
							setTimeout(goBack, 1000);
						}else{
							goBack();
						}
					},
    /**
     * 提交前验证事件
     * @param {Object} 请求参数
     * @return {String} 验证成功返回null, 失败返回错误提示
     */
    async submit_check(param) {
                                                                                                              if (!param.application_date){
        return "申请日期不能为空";
      }
                                              let application_content_SensitiveWords = await this.filterSensitiveWords(param.application_content)
      if(application_content_SensitiveWords.length > 0){
        return '申请内容中包含敏感词: ' + application_content_SensitiveWords.join(',')
      }
          return null;
    },
    async submit(payTyep) {
      if (this.extra_info && Object.keys(this.extra_info).length > 0) {
        this.form.extra = JSON.stringify(this.extra_info);
      }
      let param = undefined;
      let func = undefined;
      if (!param) {
        param = JSON.parse(JSON.stringify(this.form));
      }
      var pm = this.events("submit_before", Object.assign({}, param)) || param;
      var msg = await this.events("submit_check", pm);
      var ret;
      if (msg) {
        this.$toast(msg, "danger");
      } else {
        if (pm["product_album"]) {
          pm["product_album"] = JSON.stringify(pm["product_album"]);
        }
        if (pm["customization_requirements"]) {
          pm["customization_requirements"] = JSON.stringify(
            pm["customization_requirements"]
          );
        }
        pm.create_by = this.userInfo.user_id;
              if (payTyep == "pay") {
          pm.pay_state = '已支付';
        }
              ret = this.events("submit_main", pm, func);
      }
      return ret;
    },
    	                    	                    	        /**
    * 获取社团用户用户列表
    */
    async get_list_user_community_users() {
        var json = await this.$get("~/api/user/get_list?user_group=社团用户");
        if(json.result && json.result.list){
          json.result.list.map((o) => this.list_user_community_users.push({value:o.user_id,text:o.nickname + '-' + o.username}));
        }
        else if(json.error){
          console.error(json.error);
        }
    },
                    	        /**
    * 获取普通用户用户列表
    */
    async get_list_user_regular_user() {
        var json = await this.$get("~/api/user/get_list?user_group=普通用户");
        if(json.result && json.result.list){
          json.result.list.map((o) => this.list_user_regular_user.push({value:o.user_id,text:o.nickname + '-' + o.username}));
        }
        else if(json.error){
          console.error(json.error);
        }
    },
            async get_user_session_regular_user(){
        var _this = this;
        var json = await this.$get("~/api/user_group/get_obj?name=普通用户");
        if(json.result && json.result.obj){
          var source_table = json.result.obj.source_table;
          var user_id = _this.userInfo.user_id;
          if (user_id){
            var url = "~/api/"+source_table+"/get_obj"
            this.$get(url, { user_id: _this.userInfo.user_id }, function (res) {
              if (res.result && res.result.obj) {
                var arr = []
                for (let key in res.result.obj) {
                  arr.push(key)
                }
                var arrForm = []
                for (let key in _this.form) {
                  arrForm.push(key)
                }
                _this.form["regular_user"] = user_id
                _this.disabledObj['regular_user' + '_isDisabled'] = true
                for (var i=0;i<arr.length;i++){
                  if (arr[i]!=='examine_state' && arr[i]!=='examine_reply') {
                    for (var j = 0; j < arrForm.length; j++) {
                      if (arr[i] === arrForm[j]) {
                        if (arr[i] !== "regular_user") {
                          _this.form[arrForm[j]] = res.result.obj[arr[i]]
                          _this.disabledObj[arrForm[j] + '_isDisabled'] = true
                          break;
                        }
                      }
                    }
                  }
                }
              }
            });
          }
        }
        else if(json.error){
          console.error(json.error);
        }
    },
                	                    	                    	                    uploadFile_(type, fileType) {
      if (fileType === 'video') {
        uni.chooseVideo({
          sourceType: ['album', 'camera'],
          success: (res) => {
            this.successChoose(res.tempFilePath, type);
          },
          fail: (err) => {
            console.error('选择视频失败:', err);
            uni.showToast({
              title: '选择视频失败',
              icon: 'none'
            });
          }
        });
        return;
      }
      if (fileType === 'audio') {
        // #ifdef H5
        const input = document.createElement('input');
        input.type = 'file';
        input.accept = 'audio/*';
        input.onchange = (e) => {
          if (e.target.files[0]) {
            const url = URL.createObjectURL(e.target.files[0]);
            this.successChoose(url, type);
            input.remove();
          }
        };
        document.body.appendChild(input);
        input.click();
        return;
        // #endif
        // #ifdef APP-PLUS
        plus.gallery.pick((e) => {
          this.successChoose(e.files[0], type);
        }, null, { filter: 'none', multiple: false });
        return;
        // #endif
        // #ifdef MP-WEIXIN
        wx.chooseMessageFile({
          count: 1,
          success: (res) => {
            this.successChoose(res.tempFiles[0].path, type);
          }
        });
        return;
        // #endif
      }
    },
    // 自动计算精度处理
		toFixed: function(num){
			if (!isNaN(num)) {
				return ((num + '').indexOf('.') == -1) ? num : num.toFixed(2);
			}
		},
    change_img(key_name) {
      var _self = this;
      _self.upload_img_flag = false;
      // 选择图像方法
      uni.chooseImage({
        count: 1,
        sizeType: ['original', 'compressed'], //可以指定是原图还是压缩图，默认二者都有
        // sourceType: ['album'], //从相册选择
        success: function (res) {
          const tempFilePaths = res.tempFilePaths;
          const uploadTask = uni.uploadFile({
            url: _self.$fullUrl('~/api/application_to_join_the_league/upload?'),
            filePath: tempFilePaths[0],
            name: 'file',
            formData: {
              application_to_join_the_league: 'test',
            },
            header: {
              'x-auth-token': _self.$store.state.app.userInfo.token,
            },
            success: function (uploadFileRes) {
              var filename = JSON.parse(uploadFileRes.data).result.url;
              var img_url = filename;
              _self.form[key_name] = img_url;
            },
          });

          uploadTask.onProgressUpdate(function (res) {
            _self.percent = res.progress;
            console.log('上传进度' + res.progress);
            console.log('已经上传的数据长度' + res.totalBytesSent);
            console.log('预期需要上传的数据总长度' + res.totalBytesExpectedToSend);
          });
        },
        error: function (e) {
          console.log(e);
        },
      });
    },
    /**
     * 获取对象后获取缓存表单
     * @param {Object} json
     * @param {Object} func
     */
    get_obj_before(param) {
      var form = uni.db.get('form');
      if (form) {
        delete form.examine_state;
        delete form.examine_reply;
        this.obj = uni.push(this.obj, form);
        this.form = uni.push(this.form, form);
      }
      var arr = [];
      for (let key in form) {
        arr.push(key);
      }
      for (var i = 0; i < arr.length; i++) {
        this.disabledObj[arr[i] + '_isDisabled'] = true;
		if(arr[i] === "source_table"){
			this.form['source_table'] = form[arr[i]]
		}
		if(arr[i] === "source_id"){
			this.form['source_id'] = form[arr[i]]
		}
		if(arr[i] === "source_user_id"){
			this.form['source_user_id'] = form[arr[i]]
		}
      }
                              if (this.form["application_date"] && JSON.stringify(this.form["application_date"]).indexOf("-")===-1) {
        this.form["application_date"] = this.$toTime(parseInt(this.form["application_date"]), "yyyy-MM-dd")
      }
              uni.db.del('form');
      return param;
    },
	
														
    /**
     * 获取对象后获取缓存表单
     * @param {Object} json
     * @param {Object} func
     */
    get_obj_after(json, func) {
      var form = uni.db.get('form');
      var obj = Object.assign({}, form, this.obj);
      if (form) {
        this.obj = uni.push(this.obj, obj);
      }
      if (form) {
        this.form = uni.push(this.form, form);
      }
                                                                                if (func) {
        func(json);
      }
    },

                                handleUploadClick(key) {
      this.uploadKey = key;
      this.$refs.XeUpload.upload('file', {});
    },
    handleUploadCallback(e) {
      if (e.type == 'success') {
        try {
          if (this.uploadKey == 'checkForm') {
            this.checkForm.file = [{
              name: e.data[0].response.result.url.split('/upload/')[1],
              url: e.data[0].response.result.url,
            }];
          } else {
            this[this.uploadKey] = e.data[0].response.result.url;
          }
          uni.showToast({ title: '上传成功',icon: 'success',duration: 2000 });

        } catch (error) {
          uni.showToast({ title: '处理上传数据失败',icon: 'none',duration: 3000 });
        }
      } else {
        console.log('上传失败: ', e);
      }
    },
                  close_(type) {
                                },
    submitForm(payTyep) {
    this.payTyep = payTyep
                                                              if (this.extra_info && Object.keys(this.extra_info).length > 0) {
        this.form.extra = JSON.stringify(this.extra_info);
      }
      setTimeout(() => {
        this.submit(payTyep);
      }, 500);
    },
  },
  onLoad(e) {
    if(e.info) {
      this.extra_info = JSON.parse(decodeURIComponent(decodeURIComponent(e.info)));
    }
                      this.get_list_user_community_users();
          this.get_user_session_regular_user();
        this.get_list_user_regular_user();
                      },
};
</script>

<style lang="scss" scoped>
  .detailed_address {
    width: 100%;
    background-color: #f7f6f6;
    border: 1px solid #eaeaea;
    border-radius: 5px;
    padding: 8px;
    min-height: 35px;
  }
  .face-content {
    height: 460rpx !important;
    width: 500rpx;
    background-color: transparent !important;
  }

  .face-content .face-img {
    width: 100%;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }

  .face-content .face-img .img-wrap {
    width: 100%;
    height: 100%;
  }

  .face-content .face-img .add-img {
    flex: 1;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 32px;
  }

  .face-content button {
    font-size: 14rpx;
    margin-top: 5rpx;
  }

  .account_login .face-content {
    background-color: #ffffff;
  }

  .face-content .face-camera {
    width: 100%;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }

  // 编辑器样式
  .editor-item {
    flex: 1;
    min-height: 400px;
    border: 1px solid #e4e4e4;
    max-height: 500px;
  }
.content.audio, .content.video, .content.file {
  flex-direction: column;
  justify-content: start;
  width: calc(100% - 80px);
  align-items: start !important;
  .file-url {
    word-break: break-all;
    width: 100%;
  }
}
.pay-model .pay-model-inn {
	z-index: 9;
}
.related-notes-list {
  display: flex;
  flex-wrap: wrap;
  width: 100%;
  box-sizing: border-box;
}

.related-notes-item {
  position: relative;
  width: 160rpx;
  height: 160rpx;
  margin-right: 30rpx;
  margin-bottom: 30rpx;
  flex-shrink: 0;
}

.related-notes-image {
  width: 100% !important;
  height: 100% !important;
  border-radius: 10rpx;
  display: block;
}

.related-notes-remove {
  position: absolute;
  top: -20rpx;
  right: -20rpx;
  width: 44rpx;
  height: 44rpx;
  line-height: 44rpx;
  border-radius: 50%;
  background-color: #F56C6C;
  color: #fff;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 32rpx;
  cursor: pointer;
  box-shadow: 0 2rpx 8rpx rgba(0, 0, 0, 0.2);
}

.related-notes-add {
  width: 160rpx;
  height: 160rpx;
  border: 2rpx dashed #ccc;
  border-radius: 10rpx;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: #999;
  cursor: pointer;
  background-color: #fafafa;
  margin-bottom: 30rpx;
  flex-shrink: 0;
  box-sizing: border-box;
}

.related-notes-add text {
  font-size: 28rpx;
  margin-top: 10rpx;
}

.related-notes-add::before {
  content: "+";
  font-size: 60rpx;
  line-height: 50rpx;
  color: #ccc;
}
</style>
